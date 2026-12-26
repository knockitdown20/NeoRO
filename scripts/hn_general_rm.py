"""Systemic therapy of recurrent or metastatic head and neck squamous cell carcinoma (not nasopharynx)"""
from neoro_lib import E, S, G, HTML, a, wiki
from hn_general_common import CIT, ABSTRACT, FULL, GR, refs, META, IPD, ABS, CONG, RP2, SA2, RETRO, EARLY

P = "Head_&_Neck/Recurrent"
AT = "after:Chemo_Alone"
CPS = "CPS = PD-L1 combined positive score"


def L(text, pmid):
    """One line of a grouped entry with its citation."""
    return (text, [CIT(pmid)])


FIRST_IO = [
    E("KEYNOTE-048 (37 countries; NCT02358031)",
      "pembrolizumab alone vs pembrolizumab + platinum/5-FU vs cetuximab + platinum/5-FU (EXTREME), first line; "
      "reference trial for current practice", [
          "Randomised phase III, open label, n=882 (301 vs 281 vs 300), 2015-2017. Untreated recurrent or metastatic disease incurable by "
          "local therapy; 85% had CPS &gt;=1 and 43% CPS &gt;=20 (" + CPS + "). Primary endpoints: OS and PFS",
          CIT("31679945"), CIT("40262400"), CIT("35333599"), CIT("35381576"),
          ("Primary report, median OS vs EXTREME", [
              "Pembrolizumab alone: CPS &gt;=20 14.9 vs 10.7 months (HR 0.61, 95% CI 0.45-0.83, p=0.0007); CPS &gt;=1 12.3 vs 10.3 months "
              "(HR 0.78, 0.64-0.96, p=0.0086); all patients non-inferior (11.6 vs 10.7 months, HR 0.85, 0.71-1.03)",
              "Pembrolizumab + chemotherapy: all patients 13.0 vs 10.7 months (HR 0.77, 0.63-0.93, p=0.0034); CPS &gt;=1 HR 0.65 (0.53-0.80); "
              "CPS &gt;=20 HR 0.60 (0.45-0.82). PFS was not improved by either regimen"]),
          "5-year follow-up (median about 69 months): 5-year OS in all patients 14.4% vs 6.5% with pembrolizumab and 16.0% vs 5.2% with "
          "pembrolizumab + chemotherapy. HR for pembrolizumab alone 0.61 (0.46-0.81) in CPS &gt;=20 and 0.74 (0.61-0.89) in CPS &gt;=1; for the "
          "combination 0.63 (0.47-0.84), 0.65 (0.53-0.79) and, in all patients, 0.72 (0.60-0.86)",
          "By CPS (post hoc): CPS &lt;1 (n=128) HR 1.51 (0.96-2.37) for pembrolizumab alone and 1.21 (0.76-1.94) for the combination; CPS 1-19 "
          "(n=373) HR 0.86 (0.66-1.12) and 0.71 (0.54-0.94)",
          "Toxicity: grade &gt;=3 adverse events of any cause 55% (pembrolizumab) vs 85% (combination) vs 83% (EXTREME). Quality of life stayed "
          "stable, with no clinically meaningful difference between arms at week 15",
          "Conclusion: pembrolizumab alone is an appropriate first-line treatment for PD-L1-positive disease, and pembrolizumab + platinum/5-FU "
          "for recurrent or metastatic disease in general"],
      read=[ABSTRACT("31679945"), ABSTRACT("40262400"), FULL("35333599"), ABSTRACT("35381576")]),
    E("KEYNOTE-048, Japanese patients", "same three arms; subgroup report", [
        "n=67; median follow-up 71.0 months",
        CIT("39382718"),
        "5-year OS, all Japanese patients: pembrolizumab 30.4% vs 10.5% (HR 0.54, 95% CI 0.27-1.07); pembrolizumab + chemotherapy 8.0% vs 12.5% "
        "(HR 1.11, 0.57-2.16). Small numbers and wide intervals"],
      read=[ABSTRACT("39382718")], tags=["Subgroup"]),
    E("KEYNOTE-048: pembrolizumab with vs without chemotherapy",
      "indirect comparison from reconstructed survival curves; the trial itself did not test this", [
          "n=499 with CPS &gt;=1",
          CIT("42433120"),
          "CPS 1-19: median OS 12.8 months with chemotherapy vs 10.8 months without (HR 0.87, 95% CI 0.67-1.15). CPS &gt;=20: 14.7 vs 14.9 months (HR 0.96)",
          "Conclusion of the authors: a trend for the combination in CPS 1-19 and similar efficacy in CPS &gt;=20"],
      read=[ABSTRACT("42433120")], tags=["Reconstructed data"]),
    E("Finotonlimab phase III (China; NCT04146402)",
      "finotonlimab (anti-PD-1) + cisplatin/5-FU vs placebo + cisplatin/5-FU, first line", [
          "Randomised 2:1, double blind, n=370 (247 vs 123). Primary endpoint: OS",
          CIT("38942993"),
          "Median OS 14.1 vs 10.5 months (HR 0.73, 95% CI 0.57-0.95, p=0.0165)",
          "Conclusion: OS was superior to chemotherapy alone, with acceptable toxicity; the control arm had no cetuximab"],
      read=[ABSTRACT("38942993")], tags=[ABS]),
    E("CheckMate 651 (NCT02741570)", "nivolumab + ipilimumab vs EXTREME, first line", [
        "Randomised phase III, n=947; 38.3% had CPS &gt;=20. Primary endpoints: OS in all patients and in CPS &gt;=20",
        CIT("36473143"),
        "Median OS, all patients 13.9 vs 13.5 months (HR 0.95, 97.9% CI 0.80-1.13, p=0.4951); CPS &gt;=20 17.6 vs 14.6 months "
        "(HR 0.78, 97.51% CI 0.59-1.03, p=0.0469; not significant); CPS &gt;=1 15.7 vs 13.2 months (HR 0.82, 95% CI 0.69-0.97)",
        "Treatment-related grade 3-4 events 28.2% vs 70.7%",
        "Conclusion: neither primary endpoint was met"],
      read=[FULL("36473143")]),
    E("KESTREL (NCT02551159)", "durvalumab +/- tremelimumab vs EXTREME, first line", [
        "Randomised phase III, 2:1:1 (durvalumab + tremelimumab, durvalumab, EXTREME). Primary analysis in PD-L1-high tumours",
        CIT("36535565"),
        "Median OS, PD-L1-high: durvalumab 10.9 vs 10.9 months (HR 0.96, 95% CI 0.69-1.32); durvalumab + tremelimumab 11.2 months "
        "(HR 1.05, 0.80-1.39). Median PFS was shorter (2.8 and 2.8 vs 5.4 months)",
        "Treatment-related grade 3-4 events 8.9% and 19.1% vs 53.1%",
        "Conclusion: not superior to EXTREME; responses lasted longer and toxicity was lower"],
      read=[ABSTRACT("36535565"), ABSTRACT("38430375")], tags=[ABS]),
]

FIRST_CT = [
    E("EXTREME: quality of life and HPV status", "later reports of the trial described above on this page", [
        CIT("20335368"), CIT("24577117"),
        "Quality of life was not worse with cetuximab; at cycle 3, pain, swallowing, speech and social eating favoured the cetuximab arm",
        "p16 was positive in 10% and HPV in 5% of 416 tumours. Both were associated with longer survival, and the benefit of cetuximab did not "
        "depend on either"],
      read=[FULL("20335368"), FULL("24577117")]),
    E("CHANGE-2 (China; NCT02383966)", "reduced-dose platinum/5-FU + cetuximab vs the same chemotherapy alone, first line", [
        "Randomised phase III, n=243 (164 vs 79). Primary endpoint: PFS (independent review)",
        CIT("34418665"),
        "Median PFS 5.5 vs 4.2 months (HR 0.57, 95% CI 0.40-0.80); median OS 11.1 vs 8.9 months (HR 0.69, 0.50-0.93); response 50.0% vs 26.6%",
        "Conclusion: confirms the benefit of adding cetuximab"],
      read=[ABSTRACT("34418665")], tags=[ABS]),
    E("GORTEC 2014-01 TPExtreme (France, Spain, Germany; NCT02268695)",
      "TPEx (docetaxel, cisplatin, cetuximab x4) vs EXTREME (x6), first line, age 18-70, PS 0-1", [
          "Randomised phase II, n=541, 2014-2017. TPEx had mandatory G-CSF and 2-weekly cetuximab maintenance. Primary endpoint: OS. Median "
          "follow-up 34.4 and 30.2 months",
          CIT("33684370"),
          "Median OS 14.5 vs 13.4 months (HR 0.89, 95% CI 0.74-1.08, p=0.23)",
          "Grade &gt;=3 events during chemotherapy 81% vs 93% (p&lt;0.0001)",
          "Conclusion: OS was not improved, but TPEx was less toxic and is an alternative to EXTREME, above all when upfront pembrolizumab is not suitable"],
      read=[ABSTRACT("33684370")], tags=[RP2, ABS]),
    E("SPECTRUM (26 countries; NCT00460265)", "cisplatin/5-FU +/- panitumumab, first line", [
        "Randomised phase III, n=657, 2007-2009. Primary endpoint: OS",
        CIT("23746666"),
        "Median OS 11.1 vs 9.0 months (HR 0.873, 95% CI 0.729-1.046, p=0.1403); median PFS 5.8 vs 4.6 months (HR 0.780, 0.659-0.922, p=0.0036)",
        "Grade 3-4 skin or eye toxicity 19% vs 2%",
        "Conclusion: PFS was longer, OS was not"],
      read=[ABSTRACT("23746666")], tags=[ABS]),
    E("E5397 (ECOG)", "cisplatin + cetuximab vs cisplatin + placebo, first line", [
        "Randomised phase III, 117 evaluable patients. Primary endpoint: PFS",
        CIT("16314626"),
        "Median PFS 4.2 vs 2.7 months (HR 0.78, 95% CI 0.54-1.12); median OS 9.2 vs 8.0 months (p=0.21); response 26% vs 10% (p=0.03)",
        "Conclusion: response improved, PFS and OS did not"],
      read=[ABSTRACT("16314626")], tags=[ABS]),
    E("E1305 (ECOG-ACRIN; NCT00588770)", "platinum doublet +/- bevacizumab, first line", [
        "Randomised phase III, n=403",
        CIT("31618129"),
        "Median OS 12.6 vs 11.0 months (HR 0.87, 95% CI 0.70-1.09, p=0.22); median PFS 6.0 vs 4.3 months (p=0.0014)",
        "Treatment-related grade 3-5 bleeding 6.7% vs 0.5% and treatment-related death 9.3% vs 3.5% (p=0.022)",
        "Conclusion: no OS benefit and more toxicity"],
      read=[ABSTRACT("31618129")], tags=[ABS]),
    E("Pemetrexed phase III (NCT00293579)", "cisplatin + pemetrexed vs cisplatin + placebo, first line", [
        "Randomised phase III, double blind, n=795 (398 vs 397). Primary endpoint: OS",
        CIT("22434360"),
        "Median OS 7.3 vs 6.3 months (HR 0.87, 95% CI 0.75-1.02, p=0.082); median PFS 3.6 vs 2.8 months (HR 0.88, 0.76-1.03)",
        "Conclusion: no significant benefit in the whole population"],
      read=[ABSTRACT("22434360")], tags=[ABS]),
    E("ELAN UNFIT (GORTEC, France; NCT01884623)", "cetuximab vs methotrexate, first line, frail patients aged 70 or over", [
        "Randomised phase III, n=82, 2013-2018, stopped for futility; 43% had PS 2. Primary endpoint: failure-free survival. Median follow-up 43.3 months",
        CIT("38432247"),
        "Median failure-free survival 1.4 vs 1.9 months (adjusted HR 1.03, 95% CI 0.66-1.61, p=0.89). Grade &gt;=3 events 63% vs 73%",
        "Conclusion: cetuximab was not better than methotrexate"],
      read=[ABSTRACT("38432247")], tags=[EARLY, ABS]),
    E("Chemotherapy without targeted drugs, 1983-2008", "phase III and similar randomised trials: combinations raised response rates, not survival", [
        L("E1395 (n=218), cisplatin/5-FU vs cisplatin/paclitaxel: median OS 8.7 vs 8.1 months, response 27% vs 26%", "15908667"),
        L("E1393 (n=210), high- vs low-dose paclitaxel + cisplatin: no difference; median OS 7.3 months, grade 5 toxicity 10.5%", "11181673"),
        L("EORTC, cisplatin/methotrexate/bleomycin/vincristine vs cisplatin/5-FU vs cisplatin: response 34% vs 31% vs 15%, no survival difference", "7522527"),
        L("SWOG (n=277), cisplatin/5-FU vs carboplatin/5-FU vs methotrexate: response 32% vs 21% vs 10%, similar survival", "1634913"),
        L("Jacobs 1992 (n=249), cisplatin/5-FU vs cisplatin vs 5-FU: response 32% vs 17% vs 13%; median OS 5.7 months, no difference", "1732427"),
        L("Schrijvers 1998 (n=244), cisplatin/5-FU +/- interferon alfa-2b: median OS 6.0 months with vs 6.3 months without (p=0.49)", "9508190"),
        L("EORTC (n=273), edatrexate vs methotrexate: response 21% vs 16%, median OS 6 months in both arms", "7602354"),
        L("Vogl 1985 (n=163), methotrexate/bleomycin/cisplatin vs methotrexate: response 48% vs 35%, median OS 5.6 months in both arms", "2408735"),
        L("Williams 1986 (n=191), cisplatin/vinblastine/bleomycin vs methotrexate: response 24% vs 16%, OS 29.0 vs 31.4 weeks", "2416423"),
        L("Hong 1983 (n=44), methotrexate vs cisplatin: median OS 6.1 vs 6.3 months", "6190545"),
        L("SWOG 1985 (n=100), methotrexate vs cisplatin: median OS 20 vs 18 weeks", "4040421"),
        L("Jacobs 1983 (n=80), cisplatin +/- methotrexate: response 33% with vs 18% without (p=0.11), no survival difference", "6352004"),
        L("Morton 1985 (n=116), 2x2 trial of cisplatin and bleomycin: cisplatin lengthened median survival by 10 weeks, bleomycin did not help", "2414023"),
        L("Jehn 2008 (first 46 evaluable patients), liposomal cisplatin/5-FU vs cisplatin/5-FU: partial response 19% vs 38.8%, grade 3 renal toxicity 0% vs 23.8%", "19192656")],
      read=[ABSTRACT("15908667"), ABSTRACT("11181673"), ABSTRACT("7522527"), ABSTRACT("1634913"), ABSTRACT("1732427")], tags=[ABS]),
]

SECOND = [
    E("KEYNOTE-040 (20 countries; NCT02252042)", "pembrolizumab vs investigator's choice (methotrexate, docetaxel or cetuximab), after platinum", [
        "Randomised phase III, n=495 (247 vs 248), 2014-2016. Primary endpoint: OS",
        CIT("30509740"),
        "Median OS 8.4 vs 6.9 months (HR 0.80, 95% CI 0.65-0.98, nominal p=0.0161)",
        "Treatment-related grade &gt;=3 events 13% vs 36%",
        "Conclusion: longer survival with less toxicity than standard drugs"],
      read=[ABSTRACT("30509740")], tags=[ABS]),
    E("CheckMate 141 (NCT02105636)", "nivolumab vs investigator's single drug, progression within 6 months of platinum", [
        "Randomised phase III, 2:1, n=361 (240 vs 121), 2014-2015. Primary endpoint: OS",
        CIT("27718784"), CIT("29884413"), CIT("28651929"),
        "First report: median OS 7.5 vs 5.1 months (HR 0.70, 97.73% CI 0.51-0.96, p=0.01); 1-year OS 36.0% vs 16.6%; median PFS 2.0 vs 2.3 months "
        "(HR 0.89, 95% CI 0.70-1.13)",
        "2-year report (minimum follow-up 24.2 months): OS HR 0.68 (0.54-0.86), 24-month OS 16.9% vs 6.0%; PD-L1 &gt;=1% HR 0.55 (0.39-0.78), "
        "PD-L1 &lt;1% HR 0.73 (0.49-1.09); benefit regardless of HPV status",
        ("34 Asian patients: OS HR 0.50 (95% CI 0.17-1.48); at 2 years median OS 12.1 vs 6.2 months", [CIT("28939066"), CIT("32583557")]),
        "Treatment-related grade 3-4 events 15.3% vs 36.9%. Quality of life stayed stable with nivolumab and worsened with standard drugs",
        "Conclusion: nivolumab prolongs OS after platinum failure"],
      read=[FULL("27718784"), FULL("29884413"), FULL("28651929"), ABSTRACT("28939066"), FULL("32583557")]),
    E("EAGLE (NCT02369874)", "durvalumab vs durvalumab + tremelimumab vs standard single drugs, after platinum", [
        "Randomised phase III, n=736 (240 vs 247 vs 249). Primary endpoint: OS",
        CIT("32294530"),
        "OS HR 0.88 (95% CI 0.72-1.08, p=0.20) for durvalumab and 1.04 (0.85-1.26, p=0.76) for the combination; 12-month OS 37.0%, 30.4% and 30.5%",
        "Conclusion: no significant OS gain with either regimen"],
      read=[ABSTRACT("32294530")], tags=[ABS]),
    E("BURAN (NCT04338399)", "paclitaxel +/- buparlisib (PI3K inhibitor), after anti-PD-1/PD-L1 therapy", [
        "Randomised phase III, 2:1, n=487, 2021-2023. Primary endpoint: OS",
        "Soulieres D, et al. ESMO Congress 2025, abstract LBA48",
        "Median OS 9.6 vs 9.7 months (HR 1.02, 95% CI 0.83-1.26, p=0.85); median PFS 4.1 months in both arms (HR 0.97, 0.77-1.22); response 30.3% vs 20.7%",
        "Grade &gt;=3 events 87.5% vs 59.4%",
        ("The earlier BERIL-1 trial (randomised phase II, n=158, after platinum) had suggested a benefit: median PFS 4.6 vs 3.5 months (HR 0.65, 0.45-0.95)", [CIT("28131786")]),
        "Conclusion: buparlisib added toxicity but no survival"],
      read=[("OncLive report of ESMO 2025", "https://www.onclive.com/view/buparlisib-plus-paclitaxel-fails-to-yield-os-benefit-in-pd-1-pd-l1-pretreated-hnscc"), ABSTRACT("28131786")],
      tags=[CONG]),
    E("INTERLINK-1 (NCT04590963)", "cetuximab +/- monalizumab (anti-NKG2A), after immunotherapy and platinum", [
        "Randomised phase III, 2:1, double blind; 216 patients in the HPV-unrelated primary analysis set; stopped for futility. Primary endpoint: OS",
        CIT("40300079"),
        "Median OS 8.8 vs 8.6 months (HR 1.00, 95% CI 0.66-1.54); median PFS 3.6 vs 3.8 months (HR 1.11, 0.79-1.57); response 15.2% vs 23.9%",
        "Conclusion: monalizumab did not improve OS"],
      read=[FULL("40300079")], tags=[EARLY]),
    E("LEAP-009 (NCT04428151)", "lenvatinib + pembrolizumab vs chemotherapy or cetuximab vs lenvatinib, after platinum and anti-PD-1/PD-L1", [
        "Randomised phase II, 3:3:2, n=374 (144, 142, 88). Primary endpoint: OS. Median follow-up 16.5 months",
        CIT("42241967"),
        "Median OS 8.4 months with the combination vs 11.3 months with standard drugs (HR 1.48, 95% CI 1.11-1.97); 10.6 months with lenvatinib alone. "
        "Treatment-related deaths 5, 1 and 3",
        "Conclusion: OS was not improved; standard drugs did better"],
      read=[ABSTRACT("42241967")], tags=[RP2, ABS]),
    E("LUX-Head &amp; Neck 1 (NCT01345682)", "afatinib vs methotrexate, after platinum", [
        "Randomised phase III, 2:1, n=483 (322 vs 161), 2012-2013. Primary endpoint: PFS. Median follow-up 6.7 months",
        CIT("25892145"),
        "Median PFS 2.6 vs 1.7 months (HR 0.80, 95% CI 0.65-0.98, p=0.030)",
        "Grade 3-4 rash or acne 10% vs 0% and diarrhoea 9% vs 2%",
        "Conclusion: a small PFS gain with manageable toxicity"],
      read=[ABSTRACT("25892145")], tags=[ABS]),
    E("LUX-Head &amp; Neck 3 (Asia; NCT01856478)", "afatinib vs methotrexate, after platinum", [
        "Randomised phase III, n=340 (228 vs 112). Primary endpoint: PFS. Median follow-up 6.4 months",
        CIT("31501887"),
        "Median PFS 2.9 vs 2.6 months (HR 0.63, 95% CI 0.48-0.82, p=0.0005); response 28% vs 13%; no significant OS difference",
        "Conclusion: confirms the PFS gain of LUX-Head &amp; Neck 1"],
      read=[FULL("31501887")]),
    E("Zalutumumab phase III (Europe, Brazil, Canada; NCT00382031)", "zalutumumab (anti-EGFR) + best supportive care vs best supportive care (optional methotrexate), after platinum failure", [
        "Randomised phase III, 2:1, n=286 (191 vs 95). Primary endpoint: OS",
        CIT("21377930"),
        "Median OS 6.7 vs 5.2 months (HR 0.77, 97.06% CI 0.57-1.05, p=0.0648); PFS HR 0.63 (95% CI 0.47-0.84, p=0.0012)",
        "Grade 3-4 rash 21% vs 0%; grade 3-4 infection 15% vs 9%",
        "Conclusion: OS was not significantly longer, PFS was"],
      read=[ABSTRACT("21377930")], tags=[ABS]),
    E("IMEX", "gefitinib 250 mg vs gefitinib 500 mg vs methotrexate, recurrent disease", [
        "Randomised phase III, n=486. Primary endpoint: OS",
        CIT("19289630"),
        "Median OS 5.6, 6.0 and 6.7 months (HR vs methotrexate 1.22, 95% CI 0.95-1.57, and 1.12, 0.87-1.43)",
        "Tumour bleeding events 8.9% and 11.4% with gefitinib vs 1.9% with methotrexate",
        "Conclusion: gefitinib did not improve OS"],
      read=[ABSTRACT("19289630")], tags=[ABS]),
    E("E1302 (ECOG; NCT00088907)", "docetaxel +/- gefitinib, PS 2 or previously treated", [
        "Randomised phase III, n=270, closed early at interim analysis",
        CIT("23460714"),
        "Median OS 7.3 months with gefitinib vs 6.0 months with placebo (HR 0.93, 95% CI 0.72-1.21, p=0.60)",
        "Conclusion: gefitinib did not improve outcome"],
      read=[ABSTRACT("23460714")], tags=[EARLY, ABS]),
    E("Other single drugs vs a standard drug", "small or negative randomised trials in previously treated or recurrent disease", [
        L("Nolatrexed vs methotrexate, two trials (n=139): median OS 3.5 vs 3.7 months", "11822760"),
        L("Gefitinib vs methotrexate vs methotrexate/5-FU (India, n=117): median OS 8.8, 7.8 and 8.1 months, no significant difference", "25756517"),
        L("Docetaxel vs methotrexate: response 27% vs 15%, same OS", "15341981"),
        L("Cabazitaxel vs methotrexate (n=101): median PFS 1.9 months in both arms, median OS 5.0 vs 3.6 months; febrile neutropenia 17.3% with cabazitaxel", "27903924"),
        L("Cabazitaxel vs docetaxel (India): 6-week disease control 13.6% vs 52.3% (p=0.017)", "29224823"),
        L("Afatinib vs cetuximab (n=121 treated): response 16.1% vs 6.5% by investigators, 8.1% vs 9.7% by central review", "24928832")],
      read=[ABSTRACT("11822760"), FULL("25756517"), ABSTRACT("15341981"), FULL("27903924"), ABSTRACT("29224823"), FULL("24928832")], tags=[RP2]),
]

METRO = [
    E("Tata Memorial phase III 2020 (India; CTRI/2015/11/006388)", "oral methotrexate + celecoxib vs IV cisplatin, palliative intent, PS 0-1", [
        "Randomised phase III, non-inferiority, n=422, 2016-2020. Methotrexate 15 mg/m2 weekly + celecoxib 200 mg twice daily vs cisplatin 75 mg/m2 "
        "3-weekly x6. Primary endpoint: OS. Median follow-up 15.73 months",
        CIT("32827483"),
        "Median OS 7.5 vs 6.1 months (HR 0.773, 95% CI 0.615-0.97, p=0.026). Grade &gt;=3 events 19% vs 30% (p=0.01)",
        ("The earlier randomised phase II (n=110) pointed the same way: median OS 249 vs 152 days (p=0.02)", [CIT("25578869")]),
        "Conclusion: oral treatment is non-inferior and less toxic, an alternative where costlier options are not feasible"],
      read=[ABSTRACT("32827483"), ABSTRACT("25578869")], tags=[ABS]),
    E("Tata Memorial low-dose nivolumab phase III 2023 (India; CTRI/2020/11/028953)", "triple metronomic therapy +/- nivolumab 20 mg every 3 weeks, palliative intent, PS 0-1", [
        "Randomised phase III, n=151 (75 vs 76). Methotrexate 9 mg/m2 weekly, celecoxib 200 mg twice daily, erlotinib 150 mg daily. Primary endpoint: 1-year OS",
        CIT("36265101"),
        "1-year OS 43.4% with nivolumab vs 16.3% without (HR 0.545, 95% CI 0.362-0.820, p=0.0036); median OS 10.1 vs 6.7 months",
        "Grade &gt;=3 events 46.1% vs 50%",
        "Conclusion: low-dose nivolumab improved OS; an alternative for patients without access to full-dose immunotherapy"],
      read=[ABSTRACT("36265101")], tags=[ABS]),
    E("TMC-I phase III (India, multicentre; CTRI/2024/01/061661)", "triple metronomic therapy + nivolumab 20 mg every 3 weeks vs paclitaxel/carboplatin, platinum-sensitive disease", [
        "Randomised phase III, non-inferiority then superiority, n=422 (211 per arm), 2024-2025. Control: paclitaxel 175 mg/m2 + carboplatin AUC 6 "
        "every 21 days. Primary endpoint: OS. Median follow-up 11.9 months",
        "Shah MJ, Noronha V, Menon NS, et al. ASCO Annual Meeting 2026, abstract LBA6007. J Clin Oncol 2026;44(suppl 17)",
        "Median OS 10.32 vs 6.21 months (HR 0.57, 95% CI 0.44-0.73, p&lt;0.0001); 1-year OS 46.37% vs 23.24%; median PFS 5.5 vs 2.7 months "
        "(HR 0.47, 0.37-0.58); response 53.4% vs 24.1%",
        "Treatment-related grade &gt;=3 events 37.1% vs 47.5%; quality of life similar",
        "The control arm contained neither full-dose immunotherapy nor cetuximab"],
      read=[("OncLive report of ASCO 2026", "https://www.onclive.com/view/tmc-i-improves-os-over-paclitaxel-carboplatin-in-platinum-sensitive-recurrent-metastatic-hnscc"),
            ("ASCO Post, October 2026", "https://ascopost.com/issues/october-25-2026/tmc-i-regimen-may-expand-treatment-access-in-advanced-head-and-neck-cancer/")], tags=[CONG]),
    E("METRO PLUS (India, single centre)", "paclitaxel/carboplatin +/- triple oral metronomic therapy, platinum-sensitive disease", [
        "Randomised, open label, n=238 (119 per arm). Erlotinib, celecoxib, methotrexate. Primary endpoint: OS",
        CIT("42308452"),
        "Median OS 10 vs 5 months (HR 0.54, 95% CI 0.41-0.72, p&lt;0.001); median PFS 6 vs 2 months (HR 0.38, 0.28-0.50); no increase in grade &gt;=3 toxicity",
        "Conclusion: a feasible first-line option where resources are limited"],
      read=[ABSTRACT("42308452")], tags=[ABS]),
    E("METRO-CHASE (India; CTRI/2021/09/036296)", "triple oral metronomic therapy vs physician's choice of chemotherapy, after platinum", [
        "Randomised phase III, n=214. Primary endpoint: OS",
        CIT("40403198"),
        "Median OS 5 vs 3.1 months (HR 0.63, 95% CI 0.47-0.83); median PFS 4.8 vs 2.7 months (HR 0.67, 0.52-0.87). Grade &gt;=3 events 28.0% vs 39.3% (p=0.03)",
        "Conclusion: effective and better tolerated than physician's choice"],
      read=[ABSTRACT("40403198")], tags=[ABS]),
    E("Kothari 2025 (India, 16 sites)", "triple metronomic therapy vs physician's choice, second line", [
        "Randomised phase III, n=114. Physician's choice included taxane, capecitabine, afatinib, anti-PD-1 or cetuximab. Median follow-up 258 days",
        CIT("40209850"),
        "Median OS 181 vs 123 days; median PFS 120 vs 70 days (p&lt;0.001)",
        "Conclusion: survival was longer with metronomic therapy"],
      read=[ABSTRACT("40209850")], tags=[ABS]),
    E("DELII (India)", "nivolumab 20 mg every 2 weeks vs docetaxel or paclitaxel, pretreated solid tumours (52% head and neck)", [
        "Randomised phase III, n=500, 2020-2024. Primary endpoint: OS",
        CIT("41604598"),
        "All tumours: median OS 5.88 vs 4.70 months (HR 0.80, 95% CI 0.66-0.97, p=0.022); 1-year OS 27.3% vs 16.9%; PFS similar (HR 1.03, 0.86-1.23)",
        "Treatment-related grade &gt;=3 events 42.5% vs 60.8% (p&lt;0.001)",
        "Conclusion: ultra-low-dose nivolumab improved OS over chemotherapy. No separate head and neck result in the abstract"],
      read=[ABSTRACT("41604598")], tags=[ABS]),
    E("Other randomised trials from India", "related questions in recurrent or metastatic disease", [
        "Poor performance status (ECOG 2-3), drug treatment vs best supportive care: see " + wiki("Head_&_Neck/Palliation", "Head and neck palliation"),
        L("RMAC, 6 months of metronomic adjuvant therapy vs observation after salvage surgery, not fit for reirradiation: no gain, "
          "2-year OS 48% vs 65.5% (HR 1.7, 95% CI 0.94-3.08)", "35367787"),
        L("Early palliative care added to palliative systemic therapy (phase III, n=180): no effect on quality of life or OS (HR 1.01, 95% CI 0.74-1.35)", "33606023"),
        L("Pantoprazole added to chemotherapy (phase II, n=120): median OS 5.6 vs 5.4 months, no gain", "38129716"),
        L("Triple metronomic therapy + low-dose nivolumab vs paclitaxel/carboplatin (phase IV; allocation not described as random in the abstract, n=154): "
          "median OS 15.13 vs 9.8 months (p&lt;0.01)", "41104574")],
      read=[ABSTRACT("35367787"), ABSTRACT("33606023"), ABSTRACT("38129716"), ABSTRACT("41104574")], tags=[ABS]),
]

FIRST_IO += [
    E("PD-1/PD-L1 inhibitor with carboplatin/paclitaxel or in patients unfit for cisplatin", "single-arm trials and randomised phase II trials", [
        L("KEYNOTE-B10 (single arm, n=101), pembrolizumab + carboplatin/paclitaxel: response 49% (95% CI 38.4-58.7), treatment-related grade 3-5 events 75%", "39038265"),
        L("FRAIL-IMMUNE (single arm, France), durvalumab + weekly carboplatin/paclitaxel: alive at 12 months 62.5% with PS 0-1 (n=64) and 51.3% with PS 2 (n=39)", "41962312"),
        L("NIVOTAX (randomised phase II, non-comparative, n=141), paclitaxel + nivolumab vs paclitaxel + cetuximab: 2-year OS 24.7% vs 13.4%, median OS similar; "
          "more deaths with nivolumab (18% vs 8.3%), mainly respiratory", "42107346"),
        L("ELDORANDO (randomised phase II, 47 of 100 planned, stopped early), pembrolizumab vs methotrexate in elderly or frail patients: 1-year OS 17.4% vs 37.5% "
          "(p=0.12), median OS 6.1 vs 9.7 months (p=0.50)", "41428603")],
      read=[FULL("39038265"), ABSTRACT("41962312"), ABSTRACT("42107346"), ABSTRACT("41428603")], tags=[RP2, SA2]),
]

FIRST_CT += [
    E("Variants of cetuximab + chemotherapy", "randomised phase II trials, first line; none changed the reference regimen", [
        L("PARTNER (n=103 treated), docetaxel/cisplatin +/- panitumumab: median PFS 6.9 vs 5.5 months (HR 0.629, 95% CI 0.395-1.002), OS HR 1.103 (0.709-1.717)", "27688102"),
        L("B490 (n=201), cetuximab/cisplatin with vs without paclitaxel: the two-drug arm was non-inferior for PFS (6 vs 7 months, HR 0.99, 95% CI 0.72-1.36)", "28950305"),
        L("CETMET, cetuximab + paclitaxel/carboplatin vs cetuximab + platinum/5-FU: median PFS 6.5 vs 4.37 months (HR 0.65, 95% CI 0.41-1.03), grade &gt;=3 events 40% vs 60%", "33114379"),
        L("CeFCiD (n=180), docetaxel added to cisplatin/5-FU/cetuximab: median OS 8.9 vs 10.6 months, treatment-related deaths 11.2% vs 6.6%", "31618704"),
        L("ADVANTAGE (n=182), cilengitide added to cisplatin/5-FU/cetuximab: no PFS gain", "24567516"),
        L("Patritumab added to cetuximab/platinum (n=87): PFS HR 0.99 (95% CI 0.6-1.7)", "31648099"),
        L("RESGEX (n=240), tomuzotuximab vs cetuximab with chemotherapy: median OS 11.6 vs 13.8 months (p=0.96)", "34482179"),
        L("TEMPER (Japan, n=61), modified EXTREME vs modified TPEx: median OS 17.4 vs 18.7 months (p=0.72)", "41661417"),
        L("Erlotinib added to platinum/docetaxel (n=120): median PFS 6.1 vs 4.4 months (HR 0.63, 95% CI 0.42-0.95), median OS 17.0 vs 13.7 months (HR 0.67, 0.43-1.04)", "42868984"),
        L("COMMENCE (n=45), methotrexate +/- cetuximab, unfit for cisplatin: median PFS 4.5 vs 2.0 months (HR 0.37), OS not different", "31903657")],
      read=[ABSTRACT("27688102"), ABSTRACT("28950305"), FULL("33114379"), ABSTRACT("31618704"), FULL("24567516"), ABSTRACT("31648099"),
            FULL("34482179"), ABSTRACT("41661417"), ABSTRACT("42868984"), FULL("31903657")], tags=[RP2]),
]

NOVEL = [
    E("LiGeR-HN1", "pembrolizumab +/- petosemtamab (EGFR x LGR5 bispecific antibody), first line, CPS &gt;=1", [
        "Randomised 1:1, phase III, nearly 700 patients. Dual primary endpoints: OS and response (blinded review)",
        "Company announcement of 28 October 2026, first interim analysis; no paper or congress presentation yet",
        "OS HR 0.50 (95% CI 0.37-0.67, p&lt;0.0001); odds ratio for response 3.17 (2.06-4.89, p&lt;0.0001), whatever the HPV status. "
        "Medians, response rates and follow-up were not given",
        ("Design paper of LiGeR-HN1 and LiGeR-HN2 (petosemtamab alone vs investigator's choice, previously treated)", [CIT("40511820")])],
      read=[("OncLive, October 2026", "https://www.onclive.com/view/petosemtamab-plus-pembrolizumab-hits-phase-3-os-orr-primary-end-points-in-pd-l1-positive-r-m-hnscc"),
            ("BioSpace, October 2026", "https://biospace.com/drug-development/genmabs-cancer-bispecific-delivers-early-os-win-in-exceedingly-positive-phase-3-readout"), ABSTRACT("40511820")],
      tags=["Company report only"]),
    E("LEAP-010 (NCT04199104)", "pembrolizumab + lenvatinib vs pembrolizumab + placebo, first line, CPS &gt;=1", [
        "Randomised phase III, double blind, n=511 (256 vs 255). Primary endpoints: response, PFS and OS",
        CIT("41818638"),
        "Response 46.1% vs 25.4%; median PFS 6.2 vs 2.8 months (HR 0.64, 95% CI 0.50-0.81); median OS 15.0 vs 17.9 months (HR 1.15, 0.91-1.45)",
        "Grade 3-4 events 66.9% vs 38.3%",
        "Conclusion: better response and PFS, but no OS gain"],
      read=[ABSTRACT("41818638")], tags=[ABS]),
    E("INDUCE-3 (NCT04128696) and INDUCE-4 (NCT04428333)", "feladilimab (ICOS agonist) added to pembrolizumab (INDUCE-3) or to pembrolizumab + platinum/5-FU (INDUCE-4), first line", [
        "Randomised phase II/III, double blind; INDUCE-3 n=315, INDUCE-4 n=117. Both were stopped early on interim data",
        CIT("41427951"),
        "INDUCE-3: OS HR 1.51 and PFS HR 1.40 (95% CI 1.05-1.86), against feladilimab; median PFS 10.1 vs 16.0 weeks",
        "INDUCE-4 (trial registry): OS HR 2.16 (0.20-23.87), PFS HR 0.70 (0.20-2.43), very few events",
        "Conclusion: feladilimab gave no benefit"],
      read=[FULL("41427951"), ("ClinicalTrials.gov NCT04428333, results", "https://classic.clinicaltrials.gov/ct2/show/NCT04428333"),
            ("EU Clinical Trials Register 2019-003981-42", "https://www.clinicaltrialsregister.eu/ctr-search/trial/2019-003981-42/results")], tags=[EARLY]),
    E("KEYNOTE-669/ECHO-304 (NCT03358472)", "pembrolizumab + epacadostat (IDO1 inhibitor) vs pembrolizumab vs EXTREME, first line", [
        "Randomised phase III, 2:1:2, n=89 (35, 19, 35); accrual was stopped in 2018 as a strategic decision. Primary endpoint: response",
        CIT("39054467"),
        "Response 31%, 21% and 34%; treatment-related grade 3-4 events 24%, 16% and 82%",
        "Conclusion: response similar to EXTREME; too small to compare survival"],
      read=[FULL("39054467")], tags=[EARLY]),
    E("Immunotherapy combinations", "randomised phase II trials; almost all negative", [
        L("CheckMate 714 (n=425), nivolumab +/- ipilimumab, first line: response 13.2% vs 18.3% in platinum-refractory disease (odds ratio 0.68, 95.5% CI 0.33-1.43)", "37022706"),
        L("CONDOR (n=267), durvalumab + tremelimumab vs each drug alone, PD-L1 low or negative, after platinum: response 7.8%, 9.2% and 1.6%", "30383184"),
        L("OPTIM (n=31), nivolumab + ipilimumab vs docetaxel after nivolumab failure: response 0% vs 17.6%, median PFS 1.97 vs 3.66 months (p=0.036)", "42471483"),
        L("ELEVATE HNSCC, magrolimab (anti-CD47) added to pembrolizumab + platinum/5-FU (52 vs 54 patients): PFS HR 1.314 (95% CI 0.809-2.136)", "41785669"),
        L("Peltopepimut-S (HPV16 vaccine) + cemiplimab vs cemiplimab (n=198): response 25.3% vs 22.9%, median OS 15.8 vs 26.9 months", "40921630"),
        L("FOCUS, UV1 (telomerase vaccine) + pembrolizumab vs pembrolizumab (50 vs 25 patients): 6-month PFS 30% vs 40%", "40220758"),
        L("PEMDA-HN, danvatirsen (STAT3) + pembrolizumab vs pembrolizumab (n=66 treated): response 15.6% vs 14.3%, stopped", "42615600"),
        L("Setanaxib + pembrolizumab vs pembrolizumab, fibroblast-rich tumours (n=55): no gain in tumour shrinkage (primary endpoint); PFS HR 0.58 (80% CI 0.38-0.89)", "42821626"),
        "TACTI-003 cohort A, eftilagimod alfa + pembrolizumab vs pembrolizumab, CPS &gt;=1 (n=118): response 32.8% vs 26.7%; CPS &gt;=20 31.0% vs 18.5% (Kristensen C, ESMO 2024)",
        "ASPEN-03 (n=189) and ASPEN-04 (n=172), evorpacept (anti-CD47) + pembrolizumab without or with chemotherapy: both missed the primary response endpoint (company report 2025)"],
      read=[FULL("37022706"), FULL("30383184"), ABSTRACT("42471483"), ABSTRACT("41785669"), FULL("40921630"), ABSTRACT("40220758"), ABSTRACT("42615600"), ABSTRACT("42821626"),
            ("ESMO 2024 abstract TACTI-003", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/primary-results-from-tacti-003-a-randomized-phase-iib-trial-comparing-eftilagimod-alpha-soluble-lag-3-plus-pembrolizumab-versus-pembrolizumab-al"),
            ("CURE, April 2025 (ASPEN)", "https://www.curetoday.com/view/evorpacept-with-keytruda-did-not-elicit-responses-in-head-and-neck-cancer")], tags=[RP2]),
    E("Drugs added to cetuximab or to a taxane", "randomised phase II trials, mostly after platinum; no clear survival gain", [
        L("Ficlatuzumab (anti-HGF) +/- cetuximab, non-comparative (n=60): median PFS 3.7 months with the combination; response 38% in HPV-negative and 0% in HPV-positive "
          "disease; led to the phase III FIERCE-HN", "36977289"),
        L("Tivantinib + cetuximab vs cetuximab (n=78): response 7.5% vs 7.9%", "32073648"),
        L("Sorafenib + cetuximab vs cetuximab (n=55): median OS 5.7 vs 9.0 months", "25593015"),
        L("Temsirolimus +/- cetuximab after cetuximab (n=80): median PFS 3.5 months in both arms", "32365226"),
        L("Cixutumumab +/- cetuximab (n=91): median PFS 2.0 vs 1.9 months", "29909907"),
        L("EMD 1201081 (TLR9 agonist) + cetuximab vs cetuximab: median PFS 1.5 vs 1.9 months", "24894651"),
        L("Vandetanib + docetaxel vs docetaxel (n=29): response 13% vs 7%, stopped", "23727257")],
      read=[ABSTRACT("36977289"), ABSTRACT("32073648"), FULL("25593015"), ABSTRACT("32365226"), ABSTRACT("29909907"), ABSTRACT("24894651"), ABSTRACT("23727257")], tags=[RP2]),
    E("New EGFR antibodies and conjugates in phase III testing", "single-arm results only; the phase III trials have not reported", [
        L("Amivantamab (EGFR x MET) alone after immunotherapy and chemotherapy, HPV-unrelated (OrigAMI-4, n=102): response 42% (95% CI 32-52), median PFS 6.8 and OS 12.5 months", "42218660"),
        L("Amivantamab + pembrolizumab, first line (n=39): response 59% (42-74), median PFS 7.7 months. The phase III OrigAMI-5 (NCT07276399) compares amivantamab + "
          "pembrolizumab + carboplatin with pembrolizumab + platinum/5-FU", "42742405"),
        L("Ficerafusp alfa (EGFR x TGF-beta) + pembrolizumab, first line: response 54% and median OS 21.3 months in 28 HPV-negative patients", "42102329"),
        L("Enfortumab vedotin + pembrolizumab, first line (n=41): response 39%, median PFS 5.1 months", "42084607"),
        L("Toripalimab + cetuximab: response 60.0% after platinum (n=45), 44.2% first line (n=43)", "42260304")],
      read=[ABSTRACT("42218660"), ABSTRACT("42742405"), ABSTRACT("42102329"), ABSTRACT("42084607"), ABSTRACT("42260304"),
            ("OncoDaily, OrigAMI-4 and -5", "https://oncodaily.com/oncolibrary/origami-4-amivantamab")], tags=[SA2]),
]

MA = [
    E("Zhang 2026", "immunotherapy vs standard treatment, by strategy, PD-L1 and line", [
        "11 phase III trials, 6,045 patients",
        CIT("41495509"),
        "First line, immunotherapy + chemotherapy or targeted drug: OS HR 0.71 (95% CI 0.62-0.81)",
        "Single-drug immunotherapy: OS benefit in second line (HR 0.79, 0.69-0.91) and in PD-L1-positive disease (HR 0.71, 0.62-0.81), but a higher risk of death in "
        "PD-L1-negative disease (HR 1.40, 1.01-1.94)",
        "Two immunotherapy drugs: no OS gain (HR 1.01, 0.90-1.12)"],
      read=[ABSTRACT("41495509")], tags=[META, ABS]),
    E("Chen Z 2026", "PD-1/PD-L1 inhibitors vs chemotherapy or cetuximab, platinum-refractory disease", [
        "5 randomised trials, 1,700 patients",
        CIT("42602046"),
        "OS HR 0.80 (95% CI 0.72-0.89); PFS HR 1.00 (0.90-1.11); grade 3-5 treatment-related events RR 0.37 (0.30-0.45)"],
      read=[ABSTRACT("42602046")], tags=[META, ABS]),
    E("Lau 2020", "all systemic therapy", [
        "55 randomised trials (1990-2019), 12,132 patients",
        CIT("32569853"),
        "Platinum-resistant disease: only PD-1/PD-L1 inhibitors improved OS (HR 0.79, 95% CI 0.70-0.90; PD-L1 &gt;=1% HR 0.72, 0.60-0.86)",
        "First line: cetuximab (HR 0.60, 0.49-0.72) and panitumumab (HR 0.76, 0.65-0.89) added to platinum prolonged PFS"],
      read=[ABSTRACT("32569853")], tags=[META, ABS]),
    E("Other meta-analyses of randomised trials", "overlapping sets of trials", [
        L("Dang 2023 (8 trials, 4,936 patients): single-drug anti-PD-1/PD-L1 OS HR 0.87 (95% CI 0.79-0.95), high PD-L1 HR 0.71 (0.55-0.90); adding anti-CTLA-4 brought no benefit", "37814950"),
        L("Chen L 2023 (5 trials, 2,576 patients), first line: PD-1 inhibitor + chemotherapy OS HR 0.73 (0.62-0.87); two immunotherapy drugs no gain", "37150013"),
        L("Xu 2023 (5 trials, 1,856 patients): immunochemotherapy OS HR 0.84 (0.76-0.94), PFS HR 0.67 (0.61-0.75), more grade 3-4 events (OR 1.39, 1.12-1.73)", "37311638"),
        L("Zhu 2021 (3 trials, 1,345 patients): single-drug anti-PD-1/PD-L1 OS HR 0.79 (0.70-0.90)", "33530227"),
        L("Zhou 2026 (3 trials), first line vs EXTREME: median OS 11.5 (one immunotherapy drug), 12.5 (two drugs) and 12.0 months (EXTREME); no significant gain", "41979190"),
        L("Kiss 2023 (13 trials), EGFR inhibitor added to chemotherapy: OS HR 0.83 (0.72-0.94), PFS HR 0.68 (0.55-0.81)", "35485982"),
        L("Winquist 2014: response to methotrexate, cisplatin and cisplatin/5-FU fell between 1980 and 2010 (cisplatin 19.6% to 8.8%)", "25200522")],
      read=[ABSTRACT("37814950"), ABSTRACT("37150013"), ABSTRACT("37311638"), ABSTRACT("33530227"), ABSTRACT("41979190"), ABSTRACT("35485982"), ABSTRACT("25200522")], tags=[META, ABS]),
    E("Network meta-analyses", "indirect comparisons; rankings differ between them", [
        L("Chen W 2025 (9 trials, 5,946 patients): CPS &gt;=20, pembrolizumab + chemotherapy ranked best for OS (HR 0.60, 95% CI 0.44-0.81); second line, nivolumab (HR 0.68, 0.54-0.86)", "40018048"),
        L("Yu 2023 (18 trials, 5,298 patients), first line: immunotherapy with (OR 2.30, 1.60-3.31) or without chemotherapy (OR 1.91, 1.33-2.76) better than EXTREME for OS at 30 months; "
          "TPEx ranked best overall by the authors", "36181527"),
        L("Jin 2020 (26 trials, 8,908 patients): pembrolizumab + cisplatin/5-FU ranked first for OS in first line, nivolumab in second line", "33488783"),
        L("He 2022 (23 trials, 5,039 patients), after platinum: PD-1 inhibitors best for OS, afatinib better for PFS", "36139631"),
        L("Zhan 2021 (24 studies, 5,285 patients), second line: single-drug immunotherapy ranked best for OS and tolerance", "34413862")],
      read=[ABSTRACT("40018048"), ABSTRACT("36181527"), ABSTRACT("33488783"), ABSTRACT("36139631"), ABSTRACT("34413862")], tags=[META, ABS]),
    E("Outcome by HPV status", "Park 2025 and Xu 2021", [
        L("Park 2025 (10 studies, 3,509 patients): average OS, first line, 20.7 months in HPV-positive vs 12.2 months in HPV-negative disease; later lines 11.1 vs 8.3 months", "40212022"),
        L("Xu 2021 (7 studies, 814 patients), PD-1/PD-L1 inhibitors: response higher in HPV-positive disease (OR 1.77, 95% CI 1.14-2.74), risk of death lower (HR 0.77, 0.60-0.99)", "33897693")],
      read=[FULL("40212022"), ABSTRACT("33897693")], tags=[META]),
    E("After failure of immunotherapy", "pooled uncontrolled data", [
        L("Boldes 2026 (14 studies, 411 patients), cetuximab-based treatment: response 47% (95% CI 37-56), median PFS 4.69 and OS 10.71 months", "42250508"),
        L("Tosoni 2025 (17 studies, 925 patients), any further line: 12-month OS 41% (35-47)", "40784281")],
      read=[ABSTRACT("42250508"), ABSTRACT("40784281")], tags=[META, ABS]),
    E("Immunotherapy + a tyrosine kinase inhibitor or other targeted drug", "pooled small early-phase trials, compared across trials", [
        L("Luo 2026 (11 trials, 1,190 patients), kinase inhibitor + anti-PD-1/PD-L1 vs anti-PD-1/PD-L1 alone: response 36.2% vs 16.6% (OR 2.79, 95% CI 1.89-4.12). "
          "The phase III LEAP-010 (see New drugs) found no survival gain", "42755420"),
        L("Sun 2026 (22 studies, 1,118 patients): response 41% (95% CI 32-49), median PFS 6.9 and OS 14.8 months; highest response with anti-EGFR combinations", "42609277")],
      read=[ABSTRACT("42755420"), ABSTRACT("42609277")], tags=[META, ABS]),
    E("Treating the primary tumour in metastatic disease (Petrelli 2025)", "local treatment of the primary vs none", [
        "48 studies, 33,637 patients, mostly retrospective",
        CIT("40056555"),
        "OS HR 0.55 (95% CI 0.49-0.61), heterogeneity 86%",
        "Conclusion of the authors: an association only, because of selection and bias"],
      read=[ABSTRACT("40056555")], tags=[META, ABS]),
]

BOXES = [
    (P, S(AT, "First line: PD-1 and PD-L1 inhibitors (added December 2026)", FIRST_IO,
          intro="In KEYNOTE-048 pembrolizumab, alone when CPS is 1 or more or with platinum/5-FU in all patients, prolonged survival compared with cetuximab + "
                "platinum/5-FU, and the gain held at 5 years. The benefit grew with PD-L1 expression; pembrolizumab alone showed none in the small group with CPS below 1. "
                "Finotonlimab + chemotherapy also prolonged survival over chemotherapy. Nivolumab + ipilimumab and durvalumab +/- tremelimumab did not beat EXTREME, but were less toxic. "
                "Salvage surgery and reirradiation are covered in the sections above.")),
    (P, S(AT, "First line: chemotherapy and anti-EGFR antibodies (added December 2026)", FIRST_CT,
          intro="Before immunotherapy, combinations of cytotoxic drugs raised response rates but not survival. Cetuximab added to platinum/5-FU prolonged survival in EXTREME and in "
                "the Chinese CHANGE-2 trial; panitumumab, bevacizumab and pemetrexed did not. TPEx (docetaxel, cisplatin, cetuximab) gave survival similar to EXTREME with less toxicity.")),
    (P, S(AT, "Second line and later (added December 2026)", SECOND,
          intro="After platinum, nivolumab (CheckMate 141) and pembrolizumab (KEYNOTE-040) prolonged survival and were less toxic than methotrexate, docetaxel or cetuximab; durvalumab did "
                "not reach significance. Oral EGFR inhibitors and zalutumumab did not prolong survival. After failure of immunotherapy the "
                "new drugs tested in the trials below (buparlisib, monalizumab, lenvatinib + pembrolizumab) did not prolong survival.")),
    (P, S(AT, "Metronomic and low-cost treatment (added December 2026)", METRO,
          intro="Randomised trials from India tested oral low-dose methotrexate, celecoxib and erlotinib, and nivolumab at 20 mg, where full-dose immunotherapy is out of reach. Oral treatment "
                "was at least as good as IV cisplatin, and adding 20 mg of nivolumab every 3 weeks prolonged survival. The combination also outperformed paclitaxel/carboplatin in a phase III "
                "trial presented in 2026. None of these trials compared against pembrolizumab or cetuximab as the routine first-line control.")),
    (P, S(AT, "New drugs and combinations (added December 2026)", NOVEL,
          intro="Most drugs added to a PD-1 inhibitor failed in randomised trials: lenvatinib raised response and PFS but not survival, and feladilimab, epacadostat, CTLA-4 inhibitors, "
                "anti-CD47 drugs and vaccines gave no clear gain. The one positive phase III result for an added drug is petosemtamab (LiGeR-HN1), so far only a company announcement.")),
    (P, S(AT, "Meta-analyses (added December 2026)", MA,
          intro="Pooled randomised data agree that PD-1/PD-L1 inhibitors prolong survival after platinum with less severe toxicity, without prolonging PFS. In first line the benefit comes from "
                "PD-1 inhibitor + chemotherapy, or a PD-1 inhibitor alone in PD-L1-positive disease. Two immunotherapy drugs together did not improve survival.")),
    (P, G(AT, "ASCO 2022: immunotherapy and biomarker testing", [
        ("Biomarkers:", "PD-L1 staining for all patients with recurrent or metastatic squamous cell carcinoma, scored as CPS (1 or more is positive). Tumour mutational burden can be "
         "used when CPS is not available or for rare tumours (10 or more is high).", ""),
        ("First line, CPS 1 or more:", "pembrolizumab alone, or pembrolizumab with platinum and 5-FU.", ""),
        ("First line, CPS below 1:", "pembrolizumab with platinum and 5-FU.", ""),
        ("After platinum:", "pembrolizumab or nivolumab, whatever the CPS.", ""),
        ("Radiotherapy in oligometastatic disease:", "can be given safely during immunotherapy, for palliation or local control, not to strengthen the immune response."
         + refs(GR("KEYNOTE-048", "31679945"), GR("KEYNOTE-048 by CPS", "35333599"), GR("KEYNOTE-040", "30509740"), GR("CheckMate 141", "27718784")), "")],
        CIT("36521102") + " Read in the summary of " + a("https://ascopost.com/articles/2023/02-february/asco-publishes-new-guideline-on-immunotherapy-biomarker-testing-in-advanced-head-and-neck-cancer/", "ASCO Post, February 2023")
        + ", which prints no grades for these recommendations.")),
    (P, G(AT, "EHNS-ESMO-ESTRO 2020, Pan-Asian adaptation 2021: recurrent or metastatic disease", [
        ("Biomarker:", "PD-L1 expression should be evaluated.", "II, B"),
        ("First line, CPS 1 or more:", "pembrolizumab alone or with platinum/5-FU. The choice can rest on CPS, tumour burden and symptoms.", "I, A; choice V, C"),
        ("First line, PD-L1-negative:", "platinum/5-FU/cetuximab is standard. Alternatives: pembrolizumab + chemotherapy; TPEx; paclitaxel/carboplatin/cetuximab.", "I, A; alternatives II, C / II, B / II, B"),
        ("Progression within 6 months of platinum:", "nivolumab."
         + refs(GR("EXTREME", "18784101"), GR("TPExtreme", "33684370"), GR("KEYNOTE-048", "31679945"), GR("CheckMate 141", "27718784")), "I, A")],
        "Pan-Asian adaptation: " + CIT("34844180") + " European original: " + CIT("33239190") + " Read at: "
        + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8710460/", "PMC full text of the adaptation") + ". No newer European version was found in December 2026.")),
    (P, G(AT, "SEOM-TTCC (Spain) 2025: recurrent or metastatic disease", [
        ("First line, CPS 20 or more:", "pembrolizumab alone is preferred; add platinum/5-FU when a response is needed because of symptoms or tumour burden.", "I, A"),
        ("First line, CPS 1-19:", "pembrolizumab + platinum/5-FU is preferred; pembrolizumab alone can be considered with comorbidity or by patient preference.", "I, A"),
        ("First line, CPS below 1:", "EXTREME; TPEx when 5-FU is contraindicated.", "I, A; TPEx II, B"),
        ("Performance status 2:", "paclitaxel + cetuximab, a single cytotoxic drug or cetuximab alone; immunotherapy case by case.", "III, C; immunotherapy IV, C"),
        ("Performance status 3 or worse:", "supportive care only.", ""),
        ("Relapse within 6 months of platinum:", "nivolumab whatever the PD-L1; no platinum doublet. Paclitaxel + cetuximab or one cytotoxic drug if anti-PD-1 treatment is not possible.", "I, A; III, C"),
        ("After pembrolizumab alone:", "EXTREME or TPEx if fit for platinum. After pembrolizumab + platinum/5-FU: paclitaxel + cetuximab."
         + refs(GR("KEYNOTE-048 by CPS", "35333599"), GR("EXTREME", "18784101"), GR("TPExtreme", "33684370"), GR("CheckMate 141", "27718784")), "III, C for paclitaxel + cetuximab")],
        CIT("41843267") + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13186868/", "PMC full text") + ".")),
    (P, G(AT, "Other guidelines", [
        ("SITC 2019:", "PD-L1 positivity is TPS 1% or CPS 1 or more, with CPS the preferred score; HPV status should not decide whether immunotherapy is given; no immunotherapy beyond "
         "progression when the patient is getting worse clinically. Written before first-line approval; an update (version 1.1, November 2024) cites the trials of anti-PD-(L)1 drugs with carboplatin/paclitaxel in frail patients.", "Consensus"),
        ("NCCN Head and Neck Cancers:", a("https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1437", "current version on the NCCN site") + " (free registration; not reproduced here).", "")],
        CIT("31307547") + " Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC6632213/", "PMC full text") + "; "
        + a("https://www.sitcancer.org/blogs/sitc-guideline-news/2024/11/18/hnscc-update-v1-point-1", "SITC update notice 2024") + ".")),
]
NAMES = {P: ["KEYNOTE-048 (5 years)", "finotonlimab phase III", "CheckMate 651", "KESTREL", "CHANGE-2", "TPExtreme", "SPECTRUM", "E1305", "E5397", "ELAN UNFIT", "KEYNOTE-040",
             "CheckMate 141 (2 years)", "EAGLE", "BURAN", "INTERLINK-1", "LUX-Head & Neck 1 and 3", "low-dose nivolumab and metronomic trials (2020-2026)", "TMC-I (ASCO 2026)",
             "LiGeR-HN1", "LEAP-010", "INDUCE-3 and -4", "meta-analyses 2020-2026", "ASCO, ESMO, SEOM-TTCC and SITC guidelines"]}
UNREADABLE = [
    "EHNS-ESMO-ESTRO 2020 guideline: no abstract or open full text on disk; read through the open Pan-Asian adaptation 2021",
    "ASCO 2022 guideline: full text not open; read in the ASCO Post summary, no grades given there",
    "SITC HNSCC version 1.1 (2024): only the update notice read, the tables are separate PDFs",
    "NICE TA1145: page refused the fetch",
    "KEYNOTE-040, SPECTRUM, EAGLE, KESTREL, TPExtreme, LEAP-010, finotonlimab: abstracts only",
]
NO_RESULTS = [
    "LiGeR-HN2 (NCT06496178), petosemtamab vs investigator's choice, previously treated: no results found, December 2026",
    "FIERCE-HN (NCT06064877), ficlatuzumab + cetuximab, HPV-negative: first interim analysis done, 20 mg/kg selected, accrual going on (AVEO, February 2026)",
    "OrigAMI-5 (NCT07276399), amivantamab + pembrolizumab + carboplatin: no results (OncoDaily, October 2026)",
    "HARMONi-HN1/AK117-302, ivonescimab + ligufalimab vs pembrolizumab: enrolling (Akeso interim report, August 2026)",
    "ILLUMINE, GORTEC 2024-04 (NCT07264075), ivonescimab +/- ligufalimab vs pembrolizumab: accrual since Q2 2026 (Summit Q3 2026 report)",
    "STELLAR-305, zanzalintinib + pembrolizumab: the sponsor will not go on to the phase III part (Exelixis, Q2 2025); phase II data not found",
    "VERSATILE-003, PDS0101 + pembrolizumab: discontinued by the sponsor for funding reasons (OncLive, August 2026)",
    "FORTIFI-HN01, ficerafusp alfa + pembrolizumab: no phase III results found",
    "Penpulimab, enoblituzumab: no randomised head and neck squamous cell results found",
]
ERRORS = []
