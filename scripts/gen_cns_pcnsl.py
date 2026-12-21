#!/usr/bin/env python3
"""NeoRO update file for Primary CNS Lymphoma (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Run: python3 scripts/gen_cns_pcnsl.py
"""
from neoro_lib import E, S, G, HTML, write, pm, doi, a

D = "2026-12-21"

TOP = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Whole-brain RT after methotrexate-based chemotherapy</b> lengthens progression-free survival but has not been shown to lengthen overall survival (G-PCNSL-SG-1, Cochrane 2014), and standard doses cause more late neurotoxicity, especially over 60.</li>
<li><b>WBRT vs autologous transplant (ASCT) as consolidation:</b> IELSG32 (36 Gy) found the two similarly effective, with better cognition after ASCT; PRECIS (40 Gy, age 60 or under) found fewer relapses and less neurocognitive decline after ASCT, with similar overall survival at 8 years. MATRix/IELSG43 (Lancet 2026) found ASCT better than non-myeloablative chemotherapy, and its authors call ASCT the preferred consolidation for fit patients.</li>
<li><b>Low-dose WBRT (23.4 Gy):</b> in NRG/RTOG 1114 (randomised phase II), adding it to R-MPV-A improved PFS (2-year 78.7% vs 54%) with no sign of cognitive harm.</li>
<li>EANO (2023) and EHA-ESMO (2024) guidelines, and the German S2k guideline (2026), are summarised in orange boxes.</li>
</ul>""")

SG1 = E("G-PCNSL-SG-1 (German PCNSL Study Group)", "methotrexate-based chemotherapy with vs without WBRT 45 Gy", [
    "Randomized, non-inferiority phase III. 551 immunocompetent patients (2000-2009), median age 63. Methotrexate 4 g/m2 for 6 cycles (with ifosfamide from 2006). WBRT 45 Gy in 30 fractions of 1.5 Gy; without WBRT, patients not in complete response received high-dose cytarabine. Primary endpoint overall survival, per protocol (318 patients).",
    "Thiel E, Korfel A, Martus P, et al. Lancet Oncol 2010. " + pm(20970380) + ". Final analysis: Korfel A, Thiel E, Martus P, et al. Neurology 2015;84(12):1242-1248 (" + doi("10.1212/WNL.0000000000001395") + "). Median follow-up 81.2 months in the final analysis.",
    ("Outcomes:", [
        "2010, per protocol: overall survival 32.4 vs 37.1 months, HR 1.06 (0.80-1.40), so non-inferiority was not proven. PFS 18.3 vs 11.9 months, p=0.14.",
        "Final analysis (intention to treat, 410 patients): overall survival HR 0.997 (0.79-1.26). In patients not in complete response after methotrexate, WBRT improved PFS (HR 0.58, 0.44-0.77) but not overall survival (HR 0.86). In complete responders, no PFS or overall survival difference.",
    ]),
    "Toxicity: in patients with lasting complete response, clinical neurotoxicity 49% with WBRT vs 26% without; on imaging 71% vs 46%.",
    "Conclusion: omitting WBRT did not clearly worsen overall survival, though non-inferiority was not proven; WBRT improved PFS, mainly in patients not in complete response, at the cost of more neurotoxicity.",
    "Cochrane review (Zacher J et al. Cochrane Database Syst Rev 2014;CD009211, " + doi("10.1002/14651858.CD009211.pub2") + "), based on this one trial: overall survival HR 1.01 (0.79-1.30); PFS HR 0.79 (0.63-0.99); clinical neurotoxicity RR 1.85 (0.98-3.48). Evidence is not enough to say that the two approaches give the same survival.",
], read=[("2010 abstract (QxMD)", "https://www.qxmd.com/r/20970380"), ("final analysis (University of Tübingen)", "https://bibliographie.uni-tuebingen.de/xmlui/handle/10900/66634?show=full"),
         ("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD009211.pub2/pdf/CDSR/CD009211/CD009211_abstract.pdf")])

RTOG1114 = E("NRG Oncology/RTOG 1114 (USA)", "R-MPV-A with vs without low-dose WBRT 23.4 Gy", [
    "Randomized phase II, 91 patients. Four cycles of R-MPV (rituximab, methotrexate 3.5 g/m2, procarbazine, vincristine), then low-dose WBRT 23.4 Gy in 13 fractions of 1.8 Gy or no RT, then 2 cycles of high-dose cytarabine in both arms.",
    "Omuro A, DeAngelis LM, Polley MYC, et al. Neuro Oncol 2026;28(2):371-382 (online 2025). " + doi("10.1093/neuonc/noaf221") + ", " + pm(41189315) + ". Median follow-up 4.6 years for PFS.",
    "PFS: median not reached vs 2.1 years, HR 0.47 (0.26-0.87); 2-year PFS 78.7% vs 54%. Overall survival HR 0.71 (0.35-1.42), p=0.33; 5-year 65.8% vs 58.7%. Complete response 92.3% vs 76.3%.",
    "Cognition: time to neurocognitive failure HR 0.52 (0.21-1.31), p=0.18; memory recall improved more with RT; investigator-assessed neurotoxicity at 3 years 11.9% vs 9.2%.",
    "Conclusion: low-dose WBRT improved PFS with no evidence of cognitive harm. Limits: small, interim PFS analysis, not blinded.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12904153")], tags=["Randomised phase II"])

IELSG32 = E("IELSG32, second randomisation (International Extranodal Lymphoma Study Group)", "WBRT vs ASCT (carmustine-thiotepa) after methotrexate-cytarabine-based induction", [
    "Randomized phase II, age 18-70. 118 patients with response or stable disease randomised: WBRT 1.8 Gy fractions to 36 Gy (dose as listed in the eviQ evidence summary) or carmustine-thiotepa ASCT.",
    "Ferreri AJM, Cwynarski K, Pulczynski E, et al. Lancet Haematol 2017;4(11):e510-e523. " + doi("10.1016/S2352-3026(17)30174-6") + ", " + pm(29054815) + ".",
    "2-year PFS 80% (WBRT) vs 69% (ASCT), HR 1.50 (0.83-2.71), p=0.17; both arms met the efficacy threshold. Both toxic deaths were in the ASCT arm.",
    "7-year update (Ferreri AJM et al. Leukemia 2022;36:1870-1878, " + doi("10.1038/s41375-022-01582-5") + "; median follow-up 88 months): WBRT and ASCT similarly effective; WBRT was linked to worse attention and executive function, ASCT to better attention, memory and quality of life.",
    "Conclusion: both are effective consolidations up to age 70; weigh the risk of cognitive impairment after WBRT.",
], read=[("2017 abstract (Southampton)", "https://eprints.soton.ac.uk/417131"), ("7-year update (Leukemia)", "https://www.nature.com/articles/s41375-022-01582-5"),
         ("eviQ evidence table", "https://www.eviq.org.au/Radiation-oncology/Haematology/1245-Primary-CNS-lymphoma-PCNSL-whole-brain-cons")], tags=["Randomised phase II"])

PRECIS = E("ANOCEF-GOELAMS PRECIS (France)", "WBRT 40 Gy vs ASCT (thiotepa-busulfan-cyclophosphamide), age 60 or under", [
    "Randomized non-comparative phase II, 140 patients; 97 reached consolidation (53 WBRT, 44 ASCT) after R-MBVP and R-cytarabine. WBRT 40 Gy in 2 Gy fractions.",
    "Houillier C, Taillandier L, Dureau S, et al. J Clin Oncol 2019 (" + doi("10.1200/JCO.18.00306") + "); long-term results J Clin Oncol 2022 (" + doi("10.1200/JCO.22.00491") + "). Median follow-up 98 months.",
    "2-year PFS 63% vs 87%. At 8 years: event-free survival 39% vs 67%, p=0.03; relapses 24 vs 3, HR 0.13; overall survival 65% vs 69%, p=0.90. 7 of 13 WBRT relapses salvaged with ASCT were alive and disease-free.",
    "Toxicity: treatment-related deaths 4 (WBRT, late neurotoxicity) vs 5 (ASCT). Significant decline in balance 52% vs 10% and neurocognition 64% vs 13%.",
    "Conclusion: ASCT prevented relapse well; the authors wrote that 40 Gy WBRT should be avoided as first-line treatment because of neurotoxicity.",
], read=[("2019 abstract (Institut Curie)", "https://curie.fr/publications/radiotherapy-or-autologous-stem-cell-transplantation-primary-cns-lymphoma-patients-60-years-age-and"),
         ("long-term results (ASCO Post)", "https://ascopost.com/articles/2022/07-july/consolidation-radiotherapy-vs-autologous-stem-cell-transplantation-for-primary-cns-lymphoma/")], tags=["Randomised phase II"])

IELSG43 = E("MATRix/IELSG43 (Germany, Italy, Denmark, Norway, Switzerland)", "ASCT (carmustine-thiotepa) vs non-myeloablative R-DeVIC consolidation after MATRix; no WBRT arm", [
    "Randomized phase III. 346 patients started 4 cycles of MATRix; 229 with at least partial response and enough stem cells were randomised. Age 18-65, or 66-70 with ECOG 0-2.",
    "Illerhaus G, Ferreri AJM, Wendler J, et al. Lancet 2026;408(10554):532-544. " + doi("10.1016/S0140-6736(26)00917-7") + ", " + pm(42486133) + ". Median follow-up 45.3 months.",
    "3-year PFS 78% vs 51%, HR 0.43 (0.27-0.68); 3-year overall survival 86% vs 71%, HR 0.46, p=0.0075. 3-year relapse 19% vs 45%.",
    "Toxicity: more adverse events with ASCT (14.6 vs 9.3 per patient); fatal serious adverse events after consolidation 5 vs 2.",
    "Conclusion: ASCT is the preferred consolidation for fit patients who complete induction. It applies only to the patients randomised; 116 of 346 did not reach randomisation.",
], read=[("abstract (MDC Berlin)", "https://edoc.mdc-berlin.de/26751/"), ("ASCO Post", "https://ascopost.com/articles/2026/07-july/transplant-consolidation-improves-survival-in-primary-cns-lymphoma/")])

EPPERLA = E("Meta-analysis (Epperla 2023)", "ASCT vs WBRT consolidation", [
    "2 RCTs (IELSG32, PRECIS; 240 patients) plus 9 single-arm studies; before the PRECIS long-term and IELSG43 results. Epperla N, Reljic T, Mullick Chowdhury S, et al. Hematol Oncol 2023;41(1):88-96.",
    "RCTs: overall survival HR 1.50 (0.95-2.36), PFS HR 0.99 (0.44-2.22), no significant difference. Neurocognitive decline 6% after ASCT vs 43% after WBRT (single-arm studies).",
], read=[("abstract (USF Health)", "https://healthscholars.usf.edu/rmbc/publications/autologous-hematopoietic-cell-transplantation-versus-whole-brain-radiotherapy")], tags=["Meta-analysis"])

IELSG20 = E("IELSG20", "methotrexate vs methotrexate + high-dose cytarabine, both followed by WBRT", [
    "Randomized phase II, 79 patients aged 75 or under. Ferreri AJ, Reni M, Foppoli M, et al. Lancet 2009;374:1512-1520. " + doi("10.1016/S0140-6736(09)61416-1") + ", " + pm(19767089) + ".",
    "Complete response after chemotherapy 18% vs 46%; grade 3-4 haematological toxicity 15% vs 92%. The WBRT dose was not read."],
  read=[("abstract (University of Turin)", "https://iris.unito.it/handle/2318/74607")], tags=["Randomised phase II"])

MATRIX = E("IELSG32, first randomisation (MATRix)", "methotrexate-cytarabine vs + rituximab vs + rituximab and thiotepa", [
    "Randomized phase II, 219 patients. Ferreri AJM, et al. Lancet Haematol 2016;3(5):e217-e227. " + doi("10.1016/S2352-3026(16)00036-3") + ".",
    "Complete response 23%, 30% and 49%; 7-year overall survival 21%, 37% and 56% (Leukemia 2022). The authors proposed MATRix as the standard induction for patients up to 70."],
  read=[("abstract (Southampton)", "https://eprints.soton.ac.uk/413540/")], tags=["Randomised phase II"])

HOVON = E("HOVON 105/ALLG NHL 24 (Netherlands, Australia, New Zealand)", "MBVP with vs without rituximab (then high-dose cytarabine; low-dose WBRT in responders aged 60 or under)", [
    "Randomized phase III, 199 patients. Bromberg JEC, Issa S, Bakunina K, et al. Lancet Oncol 2019;20(2):216-228 (" + doi("10.1016/S1470-2045(18)30747-2") + "); final results Neuro Oncol 2024;26(4):724-734.",
    "1-year event-free survival 49% vs 52%, HR 1.00 (0.70-1.43); final analysis HR 0.85 (0.61-1.18); 5-year overall survival 49% vs 53%. The WBRT dose was not read.",
    "Conclusion: no clear benefit from adding rituximab to MBVP."],
  read=[("2019 abstract (Erasmus University)", "https://repub.eur.nl/pub/115253"), ("2024 abstract (Erasmus University)", "https://pure.eur.nl/en/publications/survival-neurocognitive-function-and-health-related-quality-of-li/")])

ELDERLY = E("ANOCEF-GOELAMS elderly trial (France)", "methotrexate-temozolomide vs MPV-A, age 60 or more, without RT", [
    "Randomized phase II, 95 patients. Omuro A, Chinot O, Taillandier L, et al. Lancet Haematol 2015;2(6):e251-e259. " + doi("10.1016/S2352-3026(15)00074-5") + ".",
    "1-year PFS 36% in both arms; median overall survival 31 months (MPV-A) vs 14 months. No late neurotoxicity on neuropsychological testing.",
    "Still unreported: FIORELLA/IELSG45 (age 70 or more; frail patients get 23.4 Gy WBRT with temozolomide and rituximab) and BLOCAGE-01 (maintenance vs observation in older patients in complete response)."],
  read=[("abstract (Institut Curie)", "https://curie.fr/publications/methotrexate-and-temozolomide-versus-methotrexate-procarbazine-vincristine-and-cytarabine-primary"),
        ("FIORELLA registry", "https://ctv.veeva.com/study/study-on-tailored-treatment-in-elderly-patients-with-newly-diagnosed-primary-lymphoma-of-central-ner")], tags=["Randomised phase II"])

GUIDE = G("after:Overview", "EANO 2023, EHA-ESMO 2024 and German S2k 2026: radiotherapy in primary CNS lymphoma", [
    ("Consolidation in fit patients", "EHA-ESMO: high-dose chemotherapy with ASCT (thiotepa-based) [I, A]. EANO: ASCT is at least as effective as WBRT, with more acute toxicity but less late cognitive harm (level B). German: WBRT should not be a routine part of first-line treatment in younger patients who respond well to chemotherapy (strong consensus).", ""),
    ("Standard-dose WBRT", "EHA-ESMO: 36-40 Gy in 20 fractions is recommended for young patients not suitable for ASCT [I, A], and should be avoided or deferred in elderly patients [I, D]. EANO: 36-40 Gy in 1.8-2 Gy fractions for progressive or significant residual disease after chemotherapy (good practice point); avoid WBRT over age 60 (level B). WBRT raises the risk of neurotoxicity (level A).", ""),
    ("Reduced-dose WBRT", "EHA-ESMO: 23.4 Gy is an option after response to induction [III, B]. EANO: 23.4-30 Gy in complete responders, still under investigation (good practice point). German: consider low-dose WBRT when ASCT is contraindicated (consensus 83%); 23.4 Gy in 1.8 Gy fractions may be used instead of non-myeloablative consolidation (consensus 87%).", ""),
    ("Target", "Treat the whole brain, down to C2, including the meninges and the posterior two-thirds of the orbits; focal RT leads to more relapses outside the field, and there is no evidence for a focal boost (EANO, EHA-ESMO). Stereotactic RT and hippocampal sparing only within trials (EHA-ESMO).", ""),
    ("Older patients", "EHA-ESMO: watchful waiting can be considered in elderly patients in complete response after induction [II, B]. For patients unfit for high-dose methotrexate, upfront WBRT is a valid but incompletely studied palliative option [III, B].", ""),
    ("Eyes", "EANO: if consolidation WBRT is given, include both eyes (good practice point). EHA-ESMO: low-dose bilateral ocular RT can consolidate primary vitreoretinal lymphoma after response to methotrexate [IV, C].", ""),
], "From: Hoang-Xuan K, Deckert M, Ferreri AJM, et al. EANO guidelines for treatment of primary central nervous system lymphoma. Neuro Oncol 2023;25(1):37-53 ("
   + doi("10.1093/neuonc/noac196") + ", " + pm(35953526) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9825335", "PMC") + "); Ferreri AJM, Illerhaus G, Doorduijn JK, et al. Primary central nervous system lymphomas: EHA-ESMO Clinical Practice Guideline. HemaSphere 2024;8(6):e89 ("
   + doi("10.1002/hem3.89") + ", " + pm(38836097) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11148853/", "PMC") + "); Deutsche Gesellschaft für Neurologie. Primäre ZNS-Lymphome, S2k-Leitlinie, AWMF 030-059, version 6.0, May 2026 ("
   + a("https://register.awmf.org/assets/guidelines/030-059l_S2k_Primaere_ZNS-Lymphome_2026-07..pdf", "AWMF") + "; only the first part was read). Summarised and translated in NeoRO's words. "
   + "The British Society for Haematology guideline (Fox CP et al. Br J Haematol 2019;184(3):348-363) and the ILROG 2015 extranodal guideline could not be read; NCCN guidelines are not reproduced.")

SALVAGE = G("after:Salvage", "Guidelines: salvage radiotherapy", [
    ("EHA-ESMO", "Refractory disease or early relapse in fit patients: salvage ASCT or WBRT depending on earlier treatment [III, B]; WBRT for patients unfit for salvage chemotherapy [V, C]; palliative WBRT 30-36 Gy in 10 or 15 fractions (text). Over 60, consider the higher risk of neurotoxicity [IV, C].", ""),
    ("EANO", "Salvage WBRT may be offered to patients who have not had RT, possibly after induction chemotherapy (good practice point).", ""),
], "From the EANO 2023 and EHA-ESMO 2024 guidelines cited in the guideline box under Overview. Summarised in NeoRO's words.")


def main():
    write("Primary_CNS_Lymphoma",
          "Primary CNS lymphoma: G-PCNSL-SG-1 final and Cochrane, NRG/RTOG 1114 low-dose WBRT, IELSG32 and PRECIS (WBRT vs ASCT), MATRix/IELSG43, HOVON 105, IELSG20, elderly trial; EANO 2023, EHA-ESMO 2024 and German 2026 guidelines",
          D, [TOP, GUIDE,
              S("after:Chemo+/-WBRT", "WBRT after chemotherapy: randomised evidence", [SG1, RTOG1114]),
              S("after:Sequential_Chemo-WBRT", "Consolidation: WBRT vs ASCT vs chemotherapy", [IELSG32, PRECIS, IELSG43, EPPERLA, IELSG20]),
              S("after:Rituxan", "Rituximab: randomised trials", [MATRIX, HOVON]),
              S("after:Chemotherapy_alone", "Older patients", [ELDERLY]),
              SALVAGE])


if __name__ == "__main__":
    main()
