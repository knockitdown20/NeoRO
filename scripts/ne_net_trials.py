"""Well-differentiated GEP and lung NET: trials and meta-analyses (December 2026).

Boxes for Neuroendocrine/Overview (several sites), Carcinoid/GI_Carcinoid (midgut, rectal, gastric) and
Pancreatic_Endocrine_Neoplasm (pancreas only, with radiotherapy). Guidelines, staging and ASPEN are in ne_net_guidelines.py.
Every number was read at its source on 25 December 2026; audit notes in the session's notes/ne_net_trials.md.
"""
from neoro_lib import E, S, G, HTML, a, wiki  # noqa: F401
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG  # noqa: F401

OV, GI, PA = "Neuroendocrine/Overview", "Carcinoid/GI_Carcinoid", "Pancreatic_Endocrine_Neoplasm"
R3 = "Randomised phase III"
SYS = "Systematic review"
PROSP = "Prospective series"
AP = "https://ascopost.com/"

# ================================================================== OVERVIEW: PRRT
O_NETTER2 = E("NETTER-2 (international; NCT03972488)", "first-line 177Lu-DOTATATE + octreotide 30 mg vs octreotide 60 mg, newly diagnosed SSTR-positive G2-3 GEP-NET (Ki-67 10-55%)",
  ["Randomised phase III 2:1, 45 centres in 9 countries, January 2020 to October 2022, 226 patients (151 vs 75); primary endpoint progression-free survival (PFS) by central review. Singh S, Lancet 2024;403(10446):2807-2817"
   + sp(PL("[177Lu]Lu-DOTA-TATE plus long-acting octreotide versus high-dose long-acting octreotide for the treatment of newly diagnosed, advanced grade 2-3, well-differentiated, gastroenteropancreatic neuroendocrine tumours (NETTER-2)", "Singh", 2024, pmid=38851203)),
   "Median follow-up 23.2 months. Median PFS 22.8 (95% CI 19.4 to not estimable) vs 8.5 months (7.7-13.8), HR 0.276 (0.182-0.418), p&lt;0.0001.",
   "Objective response 43.0% vs 9.3%; complete response in 5 vs 0 patients.",
   "Grade 3 or higher adverse events 35% vs 27%; one myelodysplastic syndrome after PRRT. Quality of life did not differ significantly.",
   ("Subgroups, HR for PFS (eClinicalMedicine 2026;98:104109" + sp(PL("[177Lu]Lu-DOTA-TATE plus long-acting octreotide in patients with newly diagnosed, advanced, grade 2-3, gastroenteropancreatic neuroendocrine tumours: preplanned and post-hoc efficacy analyses from the randomised, phase 3 NETTER-2 trial", "Singh", 2026, pmid=42604001, doi="10.1016/j.eclinm.2026.104109")) + "):",
    ["G2 0.31 (0.18-0.53); G3 0.27 (0.14-0.49)", "Pancreatic 0.34 (0.20-0.56); gastrointestinal 0.23 (0.12-0.46)", "Median PFS with PRRT: G2 29.0, G3 22.2, pancreatic 19.4 months"])],
  read=[("MEDLINE abstract", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-38851203"), ("ASCO Post", AP + "articles/2024/06-june/advanced-neuroendocrine-tumors-adding-lu-177-dotatate-to-standard-first-line-therapy/"),
        ("subgroup paper, Seoul National University record", "https://snu.elsevierpure.com/en/publications/sup177suplulu-dota-tate-plus-long-acting-octreotide-in-patients-w/")], tags=[R3])

O_COMPETE = E("COMPETE (international; NCT03049189)", "177Lu-edotreotide vs everolimus, progressive SSTR-positive G1-2 GEP-NET",
  ["Randomised phase III 2:1, 49 centres in 14 countries, 309 patients (207 vs 102), pancreatic in 178 (57.6%); up to four cycles, one every 3 months, vs everolimus up to 30 months; primary endpoint PFS by central review. "
   "Walter T, Lancet 2026;408(10551):234-247" + sp(PL("[177Lu]Lu-edotreotide versus everolimus for gastroenteropancreatic neuroendocrine tumours (COMPETE): a phase 3, multicentre, randomised, open-label trial", "Walter", 2026, doi="10.1016/S0140-6736(26)00604-5")),
   "Median follow-up 27.5 months. Median PFS 23.9 vs 14.1 months, HR 0.67 (95% CI 0.48-0.95), p=0.022.",
   ("PFS by subgroup, months:", ["Gastroenteric 23.9 vs 12, HR 0.64 (0.38-1.08); pancreatic 24.5 vs 14.7, HR 0.70 (0.45-1.09)", "G1 30 vs 23.7, HR 0.89; G2 21.7 vs 9.2, HR 0.55 (0.37-0.82)"]),
   "Objective response 21.9% vs 4.2%. Interim overall survival 63.4 vs 58.7 months, HR 0.78 (0.5-1.1), p=0.206.",
   "Treatment-related grade 3-4 events 18% vs 40%; stopped for toxicity 1.8% vs 15.2%.",
   "The FDA did not approve the drug at its first review (reported August 2026), for manufacturing reasons and not because of the clinical data."],
  read=[("Lancet abstract", "https://www.sciencedirect.com/science/article/abs/pii/S0140673626006045"), ("Targeted Oncology, congress report", "https://www.targetedonc.com/view/compete-trial-itm-11-tops-everolimus-for-gep-net-pfs-and-os"),
        ("Targeted Oncology, FDA decision", "https://www.targetedonc.com/view/fda-does-not-approve-177lu-edotreotide-for-gep-nets")], tags=[R3])

O_CONTROL = E("CONTROL NETs (AGITG, Australia; NCT02358356)", "177Lu-DOTATATE with capecitabine-temozolomide (CAPTEM) vs PRRT alone (midgut) or CAPTEM alone (pancreatic)",
  ["Two parallel randomised phase II trials, 75 patients: midgut 33 vs 14, pancreatic 19 vs 9. J Clin Oncol 2022;40(16 suppl):4122.",
   "Midgut: PFS at 15 months 90.4% (73.1-96.8) vs 92.3% (56.6-98.9), at 36 months 60.4% vs 61.5%, HR 1.17 (0.51-2.68); response 34.4% vs 23.1%; overall survival HR 0.61 (0.19-1.94).",
   "Pancreatic: PFS at 12 months 83.3% (56.8-94.3) vs 88.9% (43.3-98.4), at 27 months 61.1% vs 33.3%, HR 0.41 (0.15-1.12), p=0.08; response 72.2% vs 33.3%.",
   "Late grade 3-4 blood toxicity in the midgut trial 6% vs 31%; one myelodysplastic syndrome."],
  read=[("ASCO abstract 4122", "https://ace.asco.org/content/369178/abstract/210669")], tags=[RP2, ABS])

O_META_WANG = E("Meta-analysis (Wang 2026)", "177Lu PRRT in neuroendocrine tumours", [
  "14 studies, 1,844 patients (2 randomised trials). Wang J, Front Endocrinol 2026, " + a("https://doi.org/10.3389/fendo.2026.1758639", "doi:10.3389/fendo.2026.1758639") + ".",
  "Pooled response 32.2% (95% CI 25.4-39.3), disease control 87.6% (82.5-92), PFS 30.87 months (22.71-39.04), overall survival 51.85 months (39.99-63.71).",
  "Myelodysplastic syndrome 2.7% (0.4-6.5), acute myeloid leukaemia 1.1%."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12960171/")], tags=[META])

O_META_RE = E("Retreatment: two meta-analyses (Strosberg 2020; Chauhan 2025)", "a second course of 177Lu PRRT after progression", [
  "Strosberg J, Cancer Treat Rev 2020: 13 studies. Median PFS 12.52 months (95% CI 9.82-15.22; 7 studies, 414 patients), overall survival 26.78 months (18.73-34.83; 2 studies, 194 patients), disease control 71% (66-75); grade 3-4 toxicity 5%; myelodysplasia or leukaemia 0% (0-2)"
  + sp(PL("Peptide receptor radiotherapy re-treatment in patients with progressive neuroendocrine tumors: A systematic review and meta-analysis", "Strosberg", 2020, pmid=33418096)) + ".",
  "Chauhan A, NANETS 2025, abstract C-27: 16 studies, 1,149 patients. Pooled median PFS 18.2 months; disease control 61.6% (55.5-67.5); myelodysplasia or leukaemia 0.243 per 100 patient-years.",
  "The studies pooled are not randomised."],
  read=[("theMednet, abstract of the 2020 paper", "https://themednet.org/publications/peptide-receptor-radiotherapy-re-treatment-in-patients-with-progressive-neuroendocrine-tumors-a-systematic-review-and-meta-analysis"),
        ("NANETS abstract C-27", "https://nanets.net/abstracts-archive/2025/2145-c27-chauhan-efficacy-and-safety-of-peptide-receptor-radionuclide-therapy-retreatment-r-prrt-practices-in-progressive-neuroendocrine-tumors-prog-nets-systematic-review-and-meta-analysis/file")], tags=[META, ABS])

#__PRRT_MORE__

# ================================================================== OVERVIEW: external beam radiotherapy
O_CHAN = E("Systematic review (Chan 2018)", "external beam radiotherapy for pancreatic and other gastrointestinal NET", [
  "11 retrospective studies: pancreatic 7 (100 patients), extra-pancreatic 4 (84 patients); median dose 50.4 Gy. Chan DL, Clin Oncol 2018" + sp(PL("External Beam Radiotherapy in the Treatment of Gastroenteropancreatic Neuroendocrine Tumours: A Systematic Review", "Chan", 2018, pmid=29615284)) + ".",
  "Neoadjuvant or adjuvant (56 patients): recurrence 15%. No surgery (44 patients): response 46%.",
  "Grade 3 or higher toxicity: acute 11%, late 4%."],
  read=[("theMednet, abstract", "https://themednet.org/publications/external-beam-radiotherapy-in-the-treatment-of-gastroenteropancreatic-neuroendocrine-tumours-a-systematic-review")], tags=[SYS, ABS])

O_UCSF = E("High-dose radiotherapy (2021)", "neuroendocrine neoplasms of several sites", [
  "45 patients, median biologically effective dose 72 Gy. PLoS One 2021;16(6):e0252574" + sp(PL("Outcomes after high-dose radiation in the management of neuroendocrine neoplasms", "", 2021, doi="10.1371/journal.pone.0252574")) + ".",
  "Median follow-up 24 months: 2-year local relapse-free survival 98%, PFS 41%, overall survival 69%; grade 3 toxicity 4%."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8171937")], tags=[RETRO])

O_PETERSON = E("MR-guided adaptive SBRT (Peterson 2026)", "gastroenteropancreatic NET", [
  "20 patients, 14 with a pancreatic tumour. Peterson JS, Cureus 2026;18(3), abstract.",
  "Median follow-up 35 months: local control 95%, median PFS 30 months (16 to not reached), acute grade 3 toxicity in 2 (10%)."],
  read=[("Cureus abstract", "https://www.cureus.com/abstracts/1658-stereotactic-magnetic-resonance-guided-adaptive-radiation-therapy-for-gastrointestinal-neuroendocrine-tumors-assessing-local-control-and-toxicity")], tags=[RETRO, ABS])

O_HUDSON = E("SABR to liver metastases (Hudson 2021)", "neuroendocrine neoplasms", [
  "25 patients, 53 liver metastases, 50 Gy in 5 fractions. Neuroendocrinology 2021" + sp(PL("Stereotactic Ablative Radiotherapy for the Management of Liver Metastases from Neuroendocrine Neoplasms: A Preliminary Study", "Hudson", 2021, pmid=33530088)) + ".",
  "Median follow-up 14 months: response 32%, 1-year local control 92%, 1-year PFS 44%; no grade 3-4 toxicity."],
  read=[("theMednet, abstract", "https://themednet.org/publications/stereotactic-ablative-radiotherapy-for-the-management-of-liver-metastases-from-neuroendocrine-neoplasms-a-preliminary-study")], tags=[RETRO, ABS])

O_NYGAARD = E("SBRT in Denmark (Dowler Nygaard 2023)", "primary and metastatic neuroendocrine tumours", [
  "21 patients, 45-67.8 Gy in 3 fractions. Acta Oncol 2023;62(6):621-626" + sp(PL("Stereotactic body radiotherapy for neuroendocrine tumours", "Dowler Nygaard", 2023, doi="10.1080/0284186X.2023.2218554")) + ".",
  "1-year local control 94%; 4 local progressions; no local progression in the 11 lung primaries."],
  read=[("Acta Oncologica", "https://medicaljournalssweden.se/actaoncologica/article/view/35005")], tags=[RETRO])

O_OLIVER = E("SBRT for primary lung NET (Oliver 2023)", "carcinoids treated without surgery", [
  "46 patients, 48 lesions, mostly 50 Gy in 5 fractions. Int J Radiat Oncol Biol Phys 2023;116(4):849-857, " + a("https://pubmed.ncbi.nlm.nih.gov/36708788/", "PubMed") + ".",
  "Median follow-up 30 months: local control 97%, 91% and 91% at 3, 6 and 9 years; overall survival 64%, 43% and 26%. No grade 3 toxicity."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10845843"), ("ASCO Post", AP + "news/february-2023/sbrt-for-patients-with-primary-lung-neuroendocrine-tumors")], tags=[RETRO])

O_NUNEZ = E("SBRT and PRRT in the same patients (Nunez 2024)", "SSTR-positive NET", [
  "21 patients, 64 SBRT targets. Endocr Oncol 2024" + sp(PL("Tolerability and outcomes of neuroendocrine tumors treated with PRRT and SBRT", "Nunez", 2024, pmid=39108462, doi="10.1530/EO-24-0001")) + ".",
  "Median follow-up 40 months: local recurrence 1.8% at 12 and 5.9% at 24 months; median PFS 12.8 months."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11301533/")], tags=[RETRO])

O_PEPIN = E("EBRT added to PRRT (Pepin, ASTRO 2025)", "177Lu PRRT with vs without external beam radiotherapy", [
  "216 patients who had PRRT, 68 of them also external beam. Int J Radiat Oncol Biol Phys 2025;123(1S):e682.",
  "No difference in PFS (p=0.30) or overall survival (p=0.81)."],
  read=[("ASTRO abstract", "https://www.sciencedirect.com/science/article/pii/S0360301625036442")], tags=[RETRO, ABS])

O_GUAN = E("Bone metastases (Guan 2019)", "palliative radiotherapy in neuroendocrine neoplasms", [
  "28 patients, 61 treatments. Adv Radiat Oncol 2019;4(3):513-519" + sp(PL("Palliative Radiotherapy for Bone Metastases in Neuroendocrine Neoplasms", "Guan", 2019)) + ".",
  "Pain improved after 55 of 61 (90%); median time to recurrence of pain 3.5 months; no difference between single and several fractions (p=0.545)."],
  read=[("DOAJ record", "https://doaj.org/article/2716be1c95554495b34cd8dc44d1f780")], tags=[RETRO, ABS])

O_OREILLY = E("Palliative radiotherapy in New Zealand (O'Reilly 2024)", "well- and poorly differentiated neuroendocrine neoplasms", [
  "79 patients, 147 courses. J Med Imaging Radiat Oncol 2024;68(1):94-102" + sp(PL("Palliative radiotherapy is effective for both well- and poorly differentiated neuroendocrine neoplasms", "O'Reilly", 2024, doi="10.1111/1754-9485.13597")) + ".",
  "Symptoms improved after 76% of the 100 courses that could be assessed; median survival 94 days."],
  read=[("University of Otago record", "https://ourarchive.otago.ac.nz/esploro/outputs/journalArticle/Palliative-radiotherapy-is-effective-for-both/9926511548901891")], tags=[RETRO, ABS])

#__RT_MORE__

# ================================================================== OVERVIEW: liver-directed
O_RETNET = E("RETNET (USA, 13 centres; NCT02724540)", "bland embolisation vs lipiodol-doxorubicin chemoembolisation vs drug-eluting beads, NET liver metastases", [
  "Randomised trial, 2017-2022, 151 patients in the two arms that were completed: bland 78, chemoembolisation 73. Primary endpoint hepatic PFS by central review. Soulen MC, NANETS 2025, abstract C-12.",
  "The drug-eluting bead arm was closed at the first safety review (serious adverse events 40%).",
  "Hepatic PFS: median 18 months after bland vs 13 months after chemoembolisation, HR 1.40 (95% CI 0.80-2.46), p=0.234. Overall PFS 15.9 vs 11.1 months, HR 1.43 (0.90-2.26), p=0.133.",
  "Major complications 44% bland vs 29% chemoembolisation; grade 3-4 toxicity 54% vs 36%.",
  "Authors: no difference in disease control; more serious toxicity with bland embolisation; drug-eluting beads are too toxic in NET."],
  read=[("NANETS abstract C-12", "https://nanets.net/abstracts-archive/2025/2130-c12-soulen-randomized-embolization-trial-for-neuroendocrine-tumors-retnet/file"), ("Targeted Oncology (medians)", "https://www.targetedonc.com/view/retnet-exploring-therapies-for-liver-metastases-in-nets")], tags=["Randomised", CONG])

O_TAI = E("Meta-analysis (Tai 2020)", "bland vs chemoembolisation for neuroendocrine tumours", [
  "8 studies, 504 patients. Curr Oncol 2020;27(6):e537-e546" + sp(PL("Comparison of transarterial bland and chemoembolization for neuroendocrine tumours: a systematic review and meta-analysis", "Tai", 2020, doi="10.3747/co.27.6205")) + ".",
  "Overall survival HR 0.96 (95% CI 0.73-1.24); major complications odds ratio 1.12 (0.47-2.64). No difference in PFS."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7755439/")], tags=[META])

O_SIRT = E("Meta-analysis (Zheng 2025)", "yttrium-90 radioembolisation of neuroendocrine liver metastases", [
  "43 studies, 2,221 patients, 2008-2025. Diagnostics 2025;16(1):111" + sp(PL("Yttrium-90 Selective Internal Radiation Therapy for Neuroendocrine Liver Metastases: An Institutional Case Series, Updated Systematic Review, and Meta-Analysis", "Zheng", 2025, doi="10.3390/diagnostics16010111")) + ".",
  "Response 40% (95% CI 32-48) and disease control 87% (83-89) by RECIST.",
  "Hepatic PFS 64%, 41% and 29% at 1, 2 and 3 years; overall survival 82%, 66%, 52% and 34% at 1, 2, 3 and 5 years.",
  "Each grade 3 or higher event below 5%."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12786313/")], tags=[META])

# ================================================================== OVERVIEW: systemic
O_CLARINET = E("CLARINET (international; NCT00353496)", "lanreotide 120 mg every 28 days vs placebo, non-functioning SSTR-positive G1-2 enteropancreatic NET (Ki-67 below 10%)", [
  "Randomised phase III, 204 patients (101 vs 103). Median PFS not reached vs 18 months, HR 0.47 (95% CI 0.30-0.73), p=0.0002. Diarrhoea 26% vs 9%.",
  "Open-label extension, final results, 89 patients: median PFS 38.5 months (30.9-59.4); pancreatic 29.7 (12.0-38.5); midgut 61.5 (30.9 to not reached). Caplin ME, Endocrine 2021"
  + sp(PL("Lanreotide autogel/depot in advanced enteropancreatic neuroendocrine tumours: final results of the CLARINET open-label extension study", "Caplin", 2021, doi="10.1007/s12020-020-02475-2")) + "."],
  read=[("PMC, extension study", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7881960"), ("ESMO news, main trial", "https://www.esmo.org/oncology-news")], tags=[R3])

O_SPINET = E("SPINET (international; NCT02683941)", "lanreotide 120 mg every 28 days vs placebo, SSTR-positive lung carcinoids", [
  "Randomised phase III, stopped early for slow accrual: 77 patients (51 vs 26), so the primary endpoint was changed. Baudin E, Endocr Relat Cancer 2024;31(9):e230337"
  + sp(PL("Treatment of advanced BP-NETS with lanreotide autogel/depot vs placebo: the phase III SPINET study", "Baudin", 2024, pmid=38913539, doi="10.1530/ERC-23-0337")) + ".",
  "Median PFS, double-blind phase: 16.6 (95% CI 11.3-21.9) vs 13.6 months (8.3 to not calculable), p=0.866.",
  "Typical carcinoid 21.9 vs 13.9 months; atypical 13.8 vs 11.0 months. Response 14.0% vs 0%."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11301421/")], tags=[R3])

O_RAD2 = E("RADIANT-2 (international; NCT00412061)", "everolimus + octreotide vs placebo + octreotide, progressive NET with carcinoid symptoms", [
  "Randomised phase III, 429 patients. Pavel ME, Hainsworth JD, Baudin E, et al. Lancet 2011;378(9808):2005-2012" + sp(PL("Everolimus plus octreotide long-acting repeatable for the treatment of advanced neuroendocrine tumours associated with carcinoid syndrome (RADIANT-2): a randomised, placebo-controlled, phase 3 study", "Pavel", 2011, pmid=22119496, doi="10.1016/S0140-6736(11)61742-X")) + ".",
  "Median PFS by central review 16.4 (95% CI 13.7-21.2) vs 11.3 months (8.4-14.6), HR 0.77 (0.59-1.00), p=0.026; the preset boundary was 0.0246, so the trial was negative."],
  read=[("Mount Sinai record (abstract)", "https://scholars.mssm.edu/en/publications/everolimus-plus-octreotide-long-acting-repeatable-for-the-treatme-2/")], tags=[R3, ABS])

O_RAD4 = E("RADIANT-4 (international; NCT01524783)", "everolimus vs placebo, progressive non-functioning G1-2 lung or gastrointestinal NET", [
  "Randomised phase III 2:1, 302 patients (205 vs 97); primary endpoint PFS by central review. Yao JC, Lancet 2016;387(10022):968-977" + sp(PL("Everolimus for the treatment of advanced, non-functional neuroendocrine tumours of the lung or gastrointestinal tract (RADIANT-4): a randomised, placebo-controlled, phase 3 study", "Yao", 2016, pmid=26703889, doi="10.1016/S0140-6736(15)00817-X")) + ".",
  "Median PFS 11.0 (95% CI 9.2-13.3) vs 3.9 months (3.6-7.4), HR 0.48 (0.35-0.67). Interim overall survival HR 0.64 (0.40-1.05)."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6063317")], tags=[R3])

O_CABINET = E("CABINET (Alliance A021602, USA; NCT03375320)", "cabozantinib 60 mg vs placebo after progression on earlier treatment (PRRT or targeted therapy)", [
  "Randomised phase III 2:1, two separate cohorts: extrapancreatic 203, pancreatic 95; primary endpoint PFS by central review. Chan JA, N Engl J Med 2025;392(7):653-665"
  + sp(PL("Phase 3 Trial of Cabozantinib to Treat Advanced Neuroendocrine Tumors", "Chan", 2025, pmid=39282913, doi="10.1056/NEJMoa2403991")) + ".",
  "Extrapancreatic: median PFS 8.4 vs 3.9 months, HR 0.38 (95% CI 0.25-0.59), p&lt;0.001; response 5% vs 0%.",
  "Pancreatic: 13.8 vs 4.4 months, HR 0.23 (0.12-0.42), p&lt;0.001; response 19% vs 0%.",
  "Grade 3 or higher adverse events 62-65% vs 23-27%."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/39282913/"), ("ASCO Post", AP + "articles/2024/10-october/cabinet-trial-supports-multitargeted-tyrosine-kinase-inhibitor-for-advanced-neuroendocrine-tumors/")], tags=[R3])

O_AXINET = E("AXINET (GETNE-1107, Spain and Italy)", "axitinib + octreotide vs placebo + octreotide, advanced G1-2 extrapancreatic NET", [
  "Randomised phase II/III, 256 patients (126 vs 130); primary endpoint PFS by the investigator. Garcia-Carbonero R, J Clin Oncol 2026"
  + sp(PL("Axitinib and Long-Acting Octreotide in Advanced Extrapancreatic Neuroendocrine Tumors", "Garcia-Carbonero", 2026, doi="10.1200/JCO-25-01808")) + ".",
  "Primary endpoint not met: 17.2 (95% CI 13.6-24.7) vs 13.1 months (10.9-18.6), HR 0.86 (0.65-1.15), p=0.324.",
  "By central review: 16.6 (13.5-24.2) vs 9.9 months (8.2-13.9), HR 0.71 (0.54-0.94), p=0.017. Response 17.5% vs 4.6% (investigator).",
  "Grade 3 or higher hypertension 30% vs 12%; stopped for toxicity 18% vs 3%."],
  read=[("ASCO Post", AP + "news/march-2026/addition-of-axitinib-to-long-acting-octreotide-in-advanced-extrapancreatic-neuroendocrine-tumors/")], tags=[R3])

O_SANETEP = E("SANET-ep (China; NCT02588170)", "surufatinib vs placebo, progressive extrapancreatic NET", [
  "Randomised phase III 2:1, 198 patients (129 vs 69); primary endpoint PFS by the investigator. Xu J, Lancet Oncol 2020" + sp(PL("Surufatinib in advanced extrapancreatic neuroendocrine tumours (SANET-ep): a randomised, double-blind, placebo-controlled, phase 3 study", "Xu", 2020)) + ".",
  "Median PFS 9.2 (95% CI 7.4-11.1) vs 3.8 months (3.7-5.7), HR 0.33 (0.22-0.50), p&lt;0.0001; central review 7.4 vs 3.9 months, HR 0.66 (0.44-0.98).",
  "Grade 3 or higher hypertension 36% vs 13%, proteinuria 19% vs 0%. 43% of the placebo group crossed over."],
  read=[("ASCO Post", AP + "news/october-2020/novel-small-molecule-inhibitor-surufatinib-for-advanced-extrapancreatic-neuroendocrine-tumors")], tags=[R3])

O_S0518 = E("SWOG S0518 (North America; NCT00569127)", "octreotide with bevacizumab vs with interferon alfa-2b, advanced G1-2 carcinoid", [
  "Randomised phase III, 427 patients (214 vs 213). Yao JC, J Clin Oncol 2017;35(15):1695-1703" + sp(PL("Phase III Prospective Randomized Comparison Trial of Depot Octreotide Plus Interferon Alfa-2b Versus Depot Octreotide Plus Bevacizumab in Patients With Advanced Carcinoid Tumors: SWOG S0518", "Yao", 2017, pmid=28384065, doi="10.1200/JCO.2016.70.4072")) + ".",
  "Median PFS by central review 16.6 (95% CI 12.9-19.6) vs 15.4 months (9.6-18.6), HR 0.93 (0.73-1.18), p=0.55. Response 12% vs 4%. No difference in overall survival."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5455764")], tags=[R3])

O_TELECAST = E("TELECAST (NCT02063659)", "telotristat ethyl 250 mg or 500 mg three times daily vs placebo, carcinoid syndrome with fewer than 4 bowel movements a day on a somatostatin analogue", [
  "Randomised phase III 1:1:1, 76 patients, 12 weeks, " + a("https://pubmed.ncbi.nlm.nih.gov/29330194/", "PubMed") + ".",
  "Urinary 5-HIAA vs placebo: -54.0% with 250 mg and -89.7% with 500 mg (both p&lt;0.001). Serious events in 5 placebo, 1 and 3 patients."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/29330194/")], tags=[R3, ABS])

O_TELESTAR = E("TELESTAR", "telotristat ethyl 250 mg or 500 mg three times daily vs placebo, carcinoid syndrome with 4 or more bowel movements a day on a somatostatin analogue", [
  "Randomised phase III 1:1:1, 135 patients (45 per arm), 12 weeks. Kulke MH, Horsch D, Caplin ME, et al. J Clin Oncol 2017;35(1):14-23" + sp(PL("Telotristat Ethyl, a Tryptophan Hydroxylase Inhibitor for the Treatment of Carcinoid Syndrome", "Kulke", 2017, doi="10.1200/JCO.2016.69.2780")) + ".",
  "Bowel movements a day vs placebo: -0.81 with 250 mg and -0.69 with 500 mg (both p&lt;0.001).",
  "Durable response (30% fewer for at least half of the trial period): 44% and 42% vs 20%; odds ratio 3.49 (95% CI 1.33-9.16) and 3.11 (1.20-8.10)."],
  read=[("full text (CORE repository)", "https://core.ac.uk/download/232591795.pdf")], tags=[R3])


# ================================================================== GI CARCINOID
G_NETTER1 = E("NETTER-1 (international; NCT01578239)", "177Lu-DOTATATE 4 x 7.4 GBq + octreotide 30 mg vs octreotide 60 mg, progressive SSTR-positive midgut NET", [
  "Randomised phase III, 41 centres in 8 countries, September 2012 to January 2016, 229 patients in the first report (116 vs 113), 231 in the final one; primary endpoint PFS. Strosberg J, N Engl J Med 2017;376(2):125-135"
  + sp(PL("Phase 3 Trial of 177Lu-Dotatate for Midgut Neuroendocrine Tumors", "Strosberg", 2017, pmid=28076709, doi="10.1056/NEJMoa1607427")) + ".",
  "PFS at 20 months 65.2% (95% CI 50.0-76.8) vs 10.8% (3.5-23.0), HR 0.21 (0.13-0.33), p&lt;0.001. Response 18% vs 3%.",
  "Final overall survival (Lancet Oncol 2021), median follow-up 76 months: 48.0 (37.4-55.2) vs 36.3 months (25.9-51.7), HR 0.84 (0.60-1.17), p=0.30; at 5 years 37.1% vs 35.4%. 36% of the control group later had PRRT.",
  "Myelodysplastic syndrome in 2 of 111 patients (2%), fatal in one.",
  "Quality of life: longer time to deterioration in global health (HR 0.41), physical function (0.52), diarrhoea (0.47) and pain (0.57)."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5895095/"), ("ASCO Post, final survival", AP + "news/november-2021/netter-1-trial-final-overall-survival-analysis-of-lu-177-dotatate-plus-long-acting-octreotide-vs-high-dose-long-acting-octreotide-for-midgut-neuroendocrine-tumors"),
        ("quality of life, PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6145708")], tags=[R3])

G_PROMID = E("PROMID (Germany; NCT00171873)", "octreotide LAR 30 mg every 28 days vs placebo, metastatic midgut NET without earlier treatment", [
  "Randomised phase III, 85 patients. Rinke A, J Clin Oncol 2009" + sp(PL("Placebo-controlled, double-blind, prospective, randomized study on the effect of octreotide LAR in the control of tumor growth in patients with metastatic neuroendocrine midgut tumors: a report from the PROMID Study Group", "Rinke", 2009, pmid=19704057)) + ".",
  "Median time to progression 14.3 vs 6 months, HR 0.34 (95% CI 0.20-0.59), p=0.000072. Stable disease at 6 months 66.7% vs 37.2%. Overall survival HR 0.81 (0.30-2.18)."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/19704057/")], tags=[R3, ABS])

G_KOLBY = E("Kolby 2003 (Sweden)", "octreotide + interferon alfa vs octreotide alone, midgut carcinoid with liver metastases", [
  "Randomised trial, 68 patients (33 vs 35). Br J Surg 2003;90(6):687-693" + sp(PL("Randomized clinical trial of the effect of interferon alpha on survival in patients with disseminated midgut carcinoid tumours", "Kolby", 2003, pmid=12808615, doi="10.1002/bjs.4149")) + ".",
  "5-year survival 56.8% vs 36.6%, not significant; lower risk of progression with interferon (p=0.008)."],
  read=[("Lund University record", "https://lup.lub.lu.se/record/308241")], tags=["Randomised", ABS])

G_SURG = E("Two meta-analyses (Almond 2017; 2021)", "resection vs no resection of the small-intestinal primary in metastatic NET", [
  "2021: 16 studies, 9,428 patients; 13 studies with adjusted analysis. Survival better with resection, HR 0.55 (95% CI 0.47-0.66); median 112 vs 60 months; 5 years 74% vs 44%, " + a("https://pubmed.ncbi.nlm.nih.gov/34941998/", "PubMed") + ".",
  "Almond LM, Eur J Surg Oncol 2017;43(10):1808-1815: 13 studies, 6 pooled; unresectable metastases. Small intestine HR 0.47 (0.35-0.55)" + sp(PL("Role of palliative resection of the primary tumour in advanced pancreatic and small intestinal neuroendocrine tumours: A systematic review and meta-analysis", "Almond", 2017, pmid=28583792)) + ".",
  "All studies are retrospective; the authors warn of selection bias. No randomised trial."],
  read=[("PubMed abstract, 2021", "https://pubmed.ncbi.nlm.nih.gov/34941998/"), ("MEDLINE abstract, 2017", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-28583792")], tags=[META, ABS])

G_GAO = E("mEMR-C vs ESD (China; NCT03982264)", "cap-assisted mucosal resection vs submucosal dissection, rectal NET up to 10 mm", [
  "Randomised non-inferiority trial, 90 patients enrolled, 79 analysed (38 vs 41). Gao X, Am J Gastroenterol 2022" + sp(PL("Modified Cap-Assisted Endoscopic Mucosal Resection Versus Endoscopic Submucosal Dissection for the Treatment of Rectal Neuroendocrine Tumors &le;10 mm: A Randomized Noninferiority Trial", "Gao", 2022, doi="10.14309/ajg.0000000000001914")) + ".",
  "Histological complete resection 97.4% vs 92.7%, difference 4.7% (90% CI -3.3 to 12.2): non-inferior. Complications in 4 vs 2 patients."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10508268")], tags=["Randomised"])

G_ZHANG = E("Network meta-analysis (Zhang 2024)", "endoscopic methods for rectal NET up to 20 mm", [
  "38 retrospective studies, 3,040 tumours. Turk J Gastroenterol 2024;35(6):440" + sp(PL("Comparative Efficacy and Acceptability of Endoscopic Methods for Rectal Neuroendocrine Neoplasms with Low Malignant Potential: A Network Meta-analysis", "Zhang", 2024, doi="10.5152/tjg.2024.23477")) + ".",
  "Cap- or ligation-assisted mucosal resection, submucosal dissection and transanal microsurgery gave more complete resections than plain mucosal resection."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11232080/")], tags=[META])

#__GI_MORE__

# ================================================================== PANCREAS: PRRT
P_OCLU = E("OCLURANDOM (France; NCT02230176)", "177Lu-DOTATATE 4 x 7.4 GBq every 8 weeks vs sunitinib 37.5 mg daily, progressive SSTR-positive pancreatic NET", [
  "Randomised, non-comparative phase II with sunitinib as an internal control, February 2015 to July 2020, 84 patients (41 vs 43); primary endpoint PFS at 12 months by central review. Baudin E, Lancet Oncol 2026.",
  "PFS at 12 months 80.5% (90% CI 67.5-89.9) vs 41.9% (29.1-55.5); median 20.7 (17.1-25.5) vs 11.0 months (8.7-13.7).",
  "Grade 3-4 events 44% vs 72%; one treatment-related death from acute leukaemia after PRRT.",
  "Authors: clinically significant activity and better quality of life during treatment; late events might affect tolerance of later treatment."],
  read=[("ASCO Post", AP + "news/june-2026/lu-177-dotatate-in-metastatic-pancreatic-neuroendocrine-tumors/")], tags=[RP2])

P_NEOLU = E("NEOLUPANET (Italy, UK and others; EudraCT 2019-002196-34)", "177Lu-DOTATATE before surgery, resectable non-functioning pancreatic NET at high risk of recurrence", [
  "Single-arm phase II, 31 patients, 26 had all 4 cycles. Partelli S, Br J Surg 2024;111(9):znae178" + sp(PL("Neoadjuvant 177Lu-DOTATATE for non-functioning pancreatic neuroendocrine tumours (NEOLUPANET): multicentre phase II study", "Partelli", 2024, pmid=39213395, doi="10.1093/bjs/znae178")) + ".",
  "Partial response in 18 of 31, stable disease in 13, no progression. 29 had surgery: 24 R0, 4 R1, 1 unresectable.",
  "No death after surgery; complications in 21 of 29, severe in 7."],
  read=[("MEDLINE abstract", "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-39213395")], tags=[SA2, ABS])

# ================================================================== PANCREAS: RT
P_PRIME = E("PRIME (Netherlands; NCT05037461) and systematic review", "MR-guided radiotherapy for pancreatic NET in multiple endocrine neoplasia type 1 (MEN1)", [
  "Phase I-II protocol: 40 Gy in 5 fractions, 20 patients planned; no results yet. Front Endocrinol 2023" + sp(PL("Precision radiotherapy using MR-linac for pancreatic neuroendocrine tumors in MEN1 patients (PRIME): a protocol for a phase I-II trial, and systematic review on available evidence for radiotherapy of pNETs", "", 2023, doi="10.3389/fendo.2023.994370")) + ".",
  "Its systematic review found 4 studies with 33 patients: complete response 5, partial 10, stable 14, progression 4, so disease control in 29 of 33 (87.9%)."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10250693/")], tags=[SYS])

P_SBRT = E("SBRT for small pancreatic NET (Lopez Gonzalez 2024)", "tumours below 2 cm", [
  "Prospective series, January 2017 to June 2023, 20 patients. Clin Transl Oncol 2024" + sp(PL("Prospective study on stereotactic body radiotherapy for small pancreatic neuroendocrine tumors: tolerance and effectiveness analysis", "", 2024, pmid=38907097, doi="10.1007/s12094-024-03538-w")) + ".",
  "Median follow-up 30 months: response 40%, stable 55%, no local progression, no toxicity above grade 2."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/38907097/")], tags=[PROSP, ABS])

P_MICH = E("Michigan (Contessa 2009)", "radiotherapy for pancreatic NET, any intent", [
  "36 patients, 49 sites, 1986-2006 (university news release on the paper in Int J Radiat Oncol Biol Phys).",
  "Response 39%; symptom relief 90%."],
  read=[("ScienceDaily, university release", "https://www.sciencedaily.com/releases/2009/11/091120094747.htm")], tags=[RETRO, ABS])

P_ZAG = E("Resected pancreatic NET: surgery alone vs with chemoradiotherapy (2012)", "chemoradiotherapy 50.4 Gy", [
  "33 patients, 16 surgery alone, 17 with chemoradiotherapy. Int J Radiat Oncol Biol Phys 2012;83(4)" + sp(PL("Resected pancreatic neuroendocrine tumors: patterns of failure and disease-related outcomes with or without radiotherapy", "", 2012)) + ".",
  "Median follow-up 28 months: 2-year local control 85% vs 90% (p=0.38); distant metastasis-free survival 46% vs 69% (p=0.10); overall survival 77% for all."],
  read=[("OSTI record", "https://www.osti.gov/biblio/22058949")], tags=[RETRO, ABS])

P_ARV = E("Positive or close margins (2012)", "pancreatic NET resected with or without radiotherapy", [
  "46 patients, 16 had radiotherapy, median 50.4 Gy. Int J Radiat Oncol Biol Phys 2012;83(3).",
  "Median follow-up 39 months: 5-year overall survival 62% (95% CI 41-77); local recurrence 10% without and 6% with radiotherapy."],
  read=[("OSTI record", "https://www.osti.gov/biblio/22058900")], tags=[RETRO, ABS])

P_SAIF = E("Chemoradiotherapy for locally advanced disease (Saif 2013)", "50.4 Gy with fluorouracil or capecitabine", [
  "6 patients, partial response in all 6. Anticancer Res 2013."],
  read=[("Anticancer Research", "https://ar.iiarjournals.org/node/12512")], tags=[RETRO, ABS])

#__PRT_MORE__

# ================================================================== PANCREAS: systemic
P_SUN = E("A6181111 (international; NCT00428597)", "sunitinib 37.5 mg vs placebo, progressive pancreatic NET", [
  "Randomised phase III, stopped early, 171 patients (86 vs 85). Final report: Faivre S, Ann Oncol 2017;28(2):339-343" + sp(PL("Sunitinib in pancreatic neuroendocrine tumors: updated progression-free survival and final overall survival from a phase III randomized study", "Faivre", 2017, pmid=27836885, doi="10.1093/annonc/mdw561")) + ".",
  "Median PFS 11.4 vs 5.5 months, HR 0.42, p&lt;0.001; central review 12.6 (95% CI 11.1-20.6) vs 5.8 months (3.8-7.2), HR 0.32 (0.18-0.55).",
  "Overall survival 38.6 (25.6-56.4) vs 29.1 months (16.4-36.8), HR 0.73 (0.50-1.06), p=0.094; 69% of the placebo group crossed over."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/27836885/")], tags=[R3, ABS])

P_RAD3 = E("RADIANT-3 (international; NCT00510068)", "everolimus 10 mg vs placebo, progressive pancreatic NET", [
  "Randomised phase III, 410 patients. Final survival: Yao JC, J Clin Oncol 2016;34(32):3906-3913" + sp(PL("Everolimus for the Treatment of Advanced Pancreatic Neuroendocrine Tumors: Overall Survival and Circulating Biomarkers From the Randomized, Phase III RADIANT-3 Study", "Yao", 2016, pmid=27621394)) + ".",
  "Median overall survival 44.0 (95% CI 35.6-51.8) vs 37.7 months (29.1-45.8), HR 0.94 (0.73-1.20), p=0.30; 85% of the placebo group crossed over."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5791842")], tags=[R3])

P_SANETP = E("SANET-p (China; NCT02589821)", "surufatinib 300 mg vs placebo, progressive pancreatic NET", [
  "Randomised phase III 2:1, 172 patients (113 vs 59). Xu J, Lancet Oncol 2020" + sp(PL("Surufatinib in advanced pancreatic neuroendocrine tumours (SANET-p): a randomised, double-blind, placebo-controlled, phase 3 study", "Xu", 2020)) + ".",
  "Median PFS 10.9 (95% CI 7.5-13.8) vs 3.7 months (2.8-5.6), HR 0.49 (0.32-0.76), p=0.0011; central review 13.9 vs 4.6 months, HR 0.34 (0.21-0.55).",
  "Grade 3 or higher hypertension 38% vs 7%, proteinuria 10% vs 2%."],
  read=[("ASCO Post", AP + "news/october-2020/surufatinib-in-advanced-pancreatic-neuroendocrine-tumors")], tags=[R3])

P_SEQ = E("SEQTOR (GETNE, Europe; NCT02246127)", "everolimus followed by streptozocin-fluorouracil vs the reverse sequence", [
  "Randomised phase III, 141 patients (72 vs 69); primary endpoint changed to PFS at 12 months of the first treatment. ESMO Open 2025;10(12):105922" + sp(PL("Streptozotocin plus 5-fluorouracil followed by everolimus or the reverse sequence in patients with advanced pancreatic neuroendocrine tumors: the SEQTOR-GETNE phase III study", "", 2025, doi="10.1016/j.esmoop.2025.105922")) + ".",
  "PFS at 12 months 71.4% (95% CI 59.4-81.6) with everolimus vs 61.8% (49.2-73.3) with chemotherapy, odds ratio 0.65 (0.32-1.32); median 19.4 vs 22.7 months.",
  "Response to the first treatment 11.6% vs 30.3%, p=0.012. Overall survival 61.7 vs 50.6 months, HR 1.43 (0.86-2.37)."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12720089")], tags=[R3])

P_E2211 = E("ECOG-ACRIN E2211 (USA; NCT01824875)", "capecitabine-temozolomide vs temozolomide, progressive G1-2 pancreatic NET", [
  "Randomised phase II, 144 patients (72 vs 72). Kunz PL, J Clin Oncol 2023;41(7):1359-1369" + sp(PL("Randomized Study of Temozolomide or Temozolomide and Capecitabine in Patients With Advanced Pancreatic Neuroendocrine Tumors (ECOG-ACRIN E2211)", "Kunz", 2023, pmid=36260828, doi="10.1200/JCO.22.01013")) + ".",
  "Median PFS 22.7 vs 14.4 months, HR 0.58, p=0.022. Final overall survival 58.7 vs 53.8 months, HR 0.82, p=0.42. MGMT deficiency was associated with response."],
  read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/36260828/")], tags=[RP2, ABS])

P_COOP = E("COOPERATE-2 (international; NCT01374451)", "everolimus + pasireotide vs everolimus, progressive pancreatic NET", [
  "Randomised phase II, 160 patients (79 vs 81). Kulke MH, Ann Oncol 2017;28(6):1309-1315" + sp(PL("A randomized, open-label, phase 2 study of everolimus in combination with pasireotide LAR or everolimus alone in advanced, well-differentiated, progressive pancreatic neuroendocrine tumors: COOPERATE-2 trial", "Kulke", 2017, pmid=28327907, doi="10.1093/annonc/mdx078")) + ".",
  "Median PFS 16.8 vs 16.6 months, HR 0.99 (95% CI 0.64-1.54). Response 20.3% vs 6.2%; grade 3-4 hyperglycaemia 37% vs 11%."],
  read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7360140")], tags=[RP2])

#__PSYS_MORE__

# ================================================================== PANCREAS: surgery
P_SURG = E("Two meta-analyses (Almond 2017; Tsoli 2020)", "resection vs no resection of the primary, metastatic pancreatic NET that cannot be fully resected", [
  "Tsoli M, Cancers 2020;12(8):2246: 10 studies, 5,551 patients with stage IV disease. 5-year overall survival 56.6% with vs 23.9% without resection; HR 2.67 (95% CI 2.24-3.18) for no resection" + sp(PL("Association of a Palliative Surgical Approach to Stage IV Pancreatic Neuroendocrine Neoplasms with Survival: A Systematic Review and Meta-Analysis", "Tsoli", 2020, doi="10.3390/cancers12082246")) + ".",
  "Almond LM, Eur J Surg Oncol 2017;43(10):1808-1815: pancreatic HR 0.43 (0.34-0.57) in favour of resection; small-bowel results on the " + wiki("Carcinoid/GI_Carcinoid", "GI carcinoid page") + ".",
  "All studies are retrospective; both groups of authors warn of selection bias. No randomised trial."],
  read=[("PMC full text, Tsoli", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7464632"), ("MEDLINE abstract, Almond", "https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-28583792")], tags=[META])

#__END_ENTRIES__

BOXES = [
    (OV, S("top", "Radioligand therapy (PRRT): randomised trials in NET of several sites", [O_NETTER2, O_COMPETE, O_CONTROL],
           intro="Trials in a single site are on their own pages: NETTER-1 (midgut) under " + wiki(GI, "GI carcinoid") + ", OCLURANDOM and NEOLUPANET under " + wiki(PA, "pancreatic endocrine neoplasm") + ". ACTION-1 (NCT05477576; 225Ac-DOTATATE vs standard treatment after 177Lu therapy, 343 patients) met its primary endpoint, PFS, according to the sponsor in October 2026; no figures have been presented (" + a("https://www.onclive.com/view/ryz101-meets-primary-pfs-end-point-in-phase-3-action-1-trial-for-post-lutetium-177-gep-nets", "OncLive") + "). COMPOSE (NCT04919226; 177Lu-edotreotide vs standard treatment, G2-3) and NETTER-3 (NCT06784752; first-line 177Lu-DOTATATE, G1-2) had no results in November 2026 (" + a("https://www.targetedonc.com/view/radioligand-therapy-trials-begin-reshaping-neuroendocrine-tumor-care", "Targeted Oncology") + ").")),
    (OV, S("top", "Radioligand therapy (PRRT): meta-analyses", [O_META_WANG, O_META_RE])),
    (OV, S("top", "External beam radiotherapy and SBRT", [O_CHAN, O_UCSF, O_PETERSON, O_HUDSON, O_NYGAARD, O_OLIVER, O_NUNEZ, O_PEPIN, O_GUAN, O_OREILLY],
           intro="No randomised trial of external beam radiotherapy or SBRT in well-differentiated NET was found. The evidence is retrospective; series limited to the pancreas are under " + wiki(PA, "pancreatic endocrine neoplasm") + ".")),
    (OV, S("top", "Liver-directed treatment", [O_RETNET, O_TAI, O_SIRT])),
    (OV, S("top", "Systemic treatment: phase III trials in NET of several sites", [O_CLARINET, O_SPINET, O_RAD2, O_RAD4, O_CABINET, O_AXINET, O_SANETEP, O_S0518, O_TELESTAR, O_TELECAST])),
    (GI, S("top", "Radioligand therapy in midgut NET", [G_NETTER1])),
    (GI, S("top", "Systemic treatment of midgut NET", [G_PROMID, G_KOLBY])),
    (GI, S("top", "Surgery and endoscopic resection", [G_SURG, G_GAO, G_ZHANG])),
    (PA, S("top", "Radioligand therapy in pancreatic NET", [P_OCLU, P_NEOLU])),
    (PA, S("top", "External beam radiotherapy and SBRT for pancreatic NET", [P_PRIME, P_SBRT, P_MICH, P_ZAG, P_ARV, P_SAIF],
           intro="No randomised trial exists. A systematic review covering pancreatic and other sites (Chan 2018) is on the " + wiki(OV, "overview page") + ".")),
    (PA, S("top", "Systemic treatment of pancreatic NET", [P_SUN, P_RAD3, P_SANETP, P_SEQ, P_E2211, P_COOP],
           intro="CABINET (cabozantinib) and CLARINET (lanreotide) included pancreatic and other NET and are on the " + wiki(OV, "overview page") + ".")),
    (PA, S("top", "Surgery of the primary in metastatic disease", [P_SURG])),
]
NAMES = {
    OV: ["NETTER-2", "COMPETE", "CONTROL NETs", "PRRT meta-analyses", "RETNET", "radioembolisation meta-analysis", "SBRT and palliative radiotherapy series", "CLARINET", "SPINET", "RADIANT-2", "RADIANT-4", "CABINET", "AXINET", "SANET-ep", "SWOG S0518", "TELESTAR", "TELECAST"],
    GI: ["NETTER-1", "PROMID", "Kolby 2003", "primary resection meta-analyses", "mEMR-C vs ESD"],
    PA: ["OCLURANDOM", "NEOLUPANET", "radiotherapy series", "sunitinib A6181111", "RADIANT-3", "SANET-p", "SEQTOR", "E2211", "COOPERATE-2", "primary resection meta-analyses"],
}
UNREADABLE = ["CLARINET main paper: read as ESMO news plus the extension study", "OCLURANDOM, AXINET, SANET-ep and SANET-p papers: read as ASCO Post reports", "SWOG S2104 (adjuvant CAPTEM): no results found"]
NO_RESULTS = ["ACTION-1 (NCT05477576): met PFS endpoint per sponsor, no figures", "COMPOSE (NCT04919226)", "NETTER-3 (NCT06784752)", "SWOG S2104 (NCT05040360)", "PRIME (NCT05037461)"]
ERRORS = []
