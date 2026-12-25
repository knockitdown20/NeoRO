"""Cervix chapter, topic B: locally advanced disease - systemic therapy with radiotherapy, sensitisers, hyperthermia.

Session 25 December 2026. Notes: /mnt/project-files/neoro-notes/cervix/cervix_b_locadv.md. PubMed records read this session.
"""
from neoro_lib import E, G, HTML, a, wiki
from cervix_common import PL, GR, refs, sp, T, Q, M

LA = "Cervix/Locally_Advanced"
MA = ["Meta-analysis"]
P2 = ["Randomised phase II"]

def GRP(name, comparison, studies, tags=(), last=()):
    """Several small studies in one entry. studies: (label, pmid, authors, title, cite, doi, [lines])."""
    from cervix_common import PMIDS, TITLES
    items, read = [], []
    for lab, pmid, au, ti, cite, doi, lines in studies:
        PMIDS.add(str(pmid))
        ti = (TITLES.get(str(pmid)) or ti).rstrip(".")
        items.append((f"<b>{lab}</b>:", list(lines) + [f"{au} {ti}. {cite}" + sp(PL(ti, au.split()[0], cite.split(";")[0][-4:], pmid=pmid, doi=doi)) + "."]))
        read.append((f"{lab.split(' (')[0]} abstract", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"))
    return E(name, comparison, items + list(last), read=read, tags=list(tags) + ["Abstract only"])


# ---------------------------------------------------------------- immunotherapy
A18 = E("KEYNOTE-A18 (ENGOT-cx11 / GOG-3047, 30 countries, 2020-2022)", "chemoradiation +/- pembrolizumab: PFS, final overall survival and quality of life", [
    "Randomised, double-blind, phase III, <b>1060 patients</b> (529 pembrolizumab, 531 placebo), FIGO 2014 IB2-IIB with positive nodes or III-IVA. Pembrolizumab 200 mg or placebo every 3 weeks x5 with chemoradiation (weekly cisplatin 40 mg/m2, external beam RT, brachytherapy), then 400 mg or placebo every 6 weeks x15. Co-primary endpoints PFS and OS. The entry in the original text gives 529 patients, which is one arm.",
    "PFS: Lorusso D, Xiang Y, Hasegawa K, et al. Lancet 2024;403(10434):1341-1350. " + PL("Pembrolizumab or placebo with chemoradiotherapy followed by pembrolizumab or placebo for newly diagnosed, high-risk, locally advanced cervical cancer", "Lorusso", 2024, pmid=38521086, doi="10.1016/S0140-6736(24)00317-9") + ". OS: Lancet 2024;404(10460):1321-1332. " + PL("overall survival results from a randomised, double-blind, placebo-controlled, phase 3 trial", "Lorusso", 2024, pmid=39288779, doi="10.1016/S0140-6736(24)01808-7") + ".",
    ("Outcomes (pembrolizumab vs placebo):", [
        "First interim, median follow-up 17.9 months: 24-month PFS 68% vs 57%; HR 0.70 (95% CI 0.55-0.89), p=0.0020.",
        "Second interim, 29.9 months: 36-month OS 82.6% (78.4-86.1) vs 74.8% (70.1-78.8); HR 0.67 (0.50-0.90), p=0.0040.",
        "Final analysis at 41.9 months (ASCO 2025, descriptive): PFS HR 0.72 (0.59-0.87), OS HR 0.73 (0.57-0.94).",
    ]),
    "Grade 3 or worse adverse events 78% vs 70%; potentially immune-mediated events 39% vs 17%.",
    "Quality of life: no meaningful difference on any scale at week 36 (1008 patients); global health difference 0.57 (95% CI -2.34 to 3.49). Randall L, Xiang Y, Matsumoto T, et al. Gynecol Oncol 2025;199:88-95. " + PL("Patient-reported outcomes from ENGOT-cx11/GOG-3047/KEYNOTE-A18", "Randall", 2025, pmid=40592026, doi="10.1016/j.ygyno.2025.06.003") + ".",
    "Critique: Penninx and colleagues note that only 51 of 193 progressing control patients went on to immunotherapy, and question the 90-week duration and access. Cancer 2025;131(4):e35749. " + PL("Pembrolizumab with chemoradiotherapy followed by pembrolizumab for stage III-IVa cervical cancer: is the KEYNOTE-A18 trial practice changing?", "Penninx", 2025, pmid=39913282, doi="10.1002/cncr.35749") + ".",
    "Conclusion: pembrolizumab with and after chemoradiation improved PFS and OS in high-risk disease.",
], read=[("PFS abstract", "https://pubmed.ncbi.nlm.nih.gov/38521086/"), ("OS abstract", "https://pubmed.ncbi.nlm.nih.gov/39288779/"),
         ("final analysis (OncLive report)", "https://www.onclive.com/view/final-phase-3-data-underscore-role-of-pembrolizumab-chemoradiotherapy-in-high-risk-locally-advanced-cervical-cancer"), ("quality of life abstract", "https://pubmed.ncbi.nlm.nih.gov/40592026/"), ("critique abstract", "https://pubmed.ncbi.nlm.nih.gov/39913282/")], tags=["Abstract only", "Final analysis: congress report"])

CALLA = T("CALLA (15 countries, 2019-2020)", "chemoradiation +/- durvalumab", 38039991, "Monk BJ, Toita T, Wu X, et al.",
    "Durvalumab versus placebo with chemoradiotherapy for locally advanced cervical cancer (CALLA): a randomised, double-blind, phase 3 trial", "Lancet Oncol 2023;24(12):1334-1348", "10.1016/S1470-2045(23)00479-5", [
    "Randomised, double-blind, phase III, 770 patients (385 per arm), FIGO 2009 IB2-IIB node-positive or stage III and above with any nodal status. Durvalumab 1500 mg or placebo every 4 weeks for up to 24 cycles with and after chemoradiation (45 Gy, weekly cisplatin 40 mg/m2 or carboplatin AUC 2, image-guided brachytherapy: HDR 27.5-30 Gy or LDR/PDR 35-40 Gy). Primary endpoint: PFS.",
    "Median follow-up 18.5 months. 12-month PFS 76.0% (95% CI 71.3-80.0) vs 73.3% (68.4-77.5); HR 0.84 (0.65-1.08), p=0.17.",
    "Serious adverse events 28% vs 23%; treatment-related deaths 5 vs 1.",
    "Circulating tumour DNA (185 patients with a baseline sample): detected in 98.9% at baseline; detection after chemoradiation preceded clinical progression by a median of 164 days. Mayadev J, Vazquez Limon JC, Ramirez Godinez FJ, et al. Ann Oncol 2025;36(9):1047-1057. " + PL("Ultrasensitive detection and tracking of circulating tumor DNA to predict relapse and survival in patients with locally advanced cervical cancer: phase III CALLA trial analyses", "Mayadev", 2025, pmid=40500687, doi="10.1016/j.annonc.2025.05.533") + ".",
    "Conclusion: well tolerated, but no PFS benefit in a population not selected by biomarker."])

GY017 = T("NRG-GY017", "atezolizumab before and with chemoradiation vs with chemoradiation only", 39788967, "Mayadev J, Zamarin D, Deng W, et al.",
    "Neoadjuvant or concurrent atezolizumab with chemoradiation for locally advanced cervical cancer: a randomized phase I trial", "Nat Commun 2025;16(1):553", "10.1038/s41467-024-55200-2", [
    "Randomised, phase I, 40 patients (36 treated), node-positive disease. Primary endpoint: expansion of tumour-associated T-cell clones.",
    "Median follow-up 25.8 months: 2-year DFS 76% vs 56%, p=0.28. No new safety signals.",
    "Conclusion: priming with checkpoint blockade was safe and immunologically active; larger trials are needed."], tags=["Randomised phase I"])

XIAO = E("Checkpoint inhibitors with chemoradiation (Xiao 2026)", "meta-analysis of CALLA and KEYNOTE-A18", [
    "Two phase III trials. Front Pharmacol 2026;17. " + PL("Immune checkpoint inhibitors plus chemoradiotherapy in locally advanced cervical cancer: meta-analysis", "Xiao", 2026, pmid=41859340, doi="10.3389/fphar.2026.1766157") + ".",
    "PFS HR 0.76 (95% CI 0.64-0.91), I2 1.7%; immune-related events OR 3.00 (1.68-5.34); grade 3 or worse events OR 1.13 (0.90-1.41). OS was not pooled.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/pharmacology/articles/10.3389/fphar.2026.1766157/full")], tags=MA)

# ---------------------------------------------------------------- induction chemotherapy
INTERLACE = E("GCIG INTERLACE (UK, Mexico, India, Italy, Brazil; 2012-2022)", "induction carboplatin-paclitaxel then chemoradiation vs chemoradiation alone", [
    "Randomised, phase III, 500 patients (250 per arm), FIGO 2008 IB1 with positive nodes, IB2, II, IIIB or IVA; 70% stage IIB, 43% node-positive. Induction: carboplatin AUC 2 and paclitaxel 80 mg/m2 weekly for 6 weeks. Chemoradiation: 45-50.4 Gy in 20-28 fractions, weekly cisplatin 40 mg/m2 x5, brachytherapy to at least 78-86 Gy EQD2. Primary endpoints: PFS and OS.",
    "McCormack M, Eminowicz G, Gallardo D, et al. Induction chemotherapy followed by standard chemoradiotherapy versus standard chemoradiotherapy alone in patients with locally advanced cervical cancer (GCIG INTERLACE): an international, multicentre, randomised phase 3 trial. Lancet 2024;404(10462):1525-1535. " + PL("Induction chemotherapy followed by standard chemoradiotherapy versus standard chemoradiotherapy alone in patients with locally advanced cervical cancer (GCIG INTERLACE)", "McCormack", 2024, pmid=39419054, doi="10.1016/S0140-6736(24)01438-7") + ".",
    ("Median follow-up 67 months, induction vs chemoradiation alone:", ["5-year PFS 72% vs 64%; HR 0.65 (95% CI 0.46-0.91), p=0.013.", "5-year OS 80% vs 72%; HR 0.60 (0.40-0.91), p=0.015."]),
    "Grade 3 or worse adverse events 59% vs 48%. Quality of life was not worse with induction: differences stayed below 5 points up to 2 years. Eminowicz G, Vaja S, Gallardo D, et al. Eur J Cancer 2025;220:115375. " + PL("Induction chemotherapy followed by chemoradiation in locally advanced cervical cancer: Quality of life outcomes of the GCIG INTERLACE trial", "Eminowicz", 2025, pmid=40139003, doi="10.1016/j.ejca.2025.115375") + ".",
    "Conclusion: six weeks of induction chemotherapy improved survival.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/39419054/"), ("quality of life abstract", "https://pubmed.ncbi.nlm.nih.gov/40139003/")], tags=["Abstract only"])

LI_NACT = T("China, tumours over 4 cm (Li 2024)", "paclitaxel-cisplatin x2 then chemoradiation vs chemoradiation alone", 37857565, "Li F, Mei F, Yin S, et al.",
    "Neoadjuvant chemotherapy combined with concurrent chemoradiotherapy versus concurrent chemoradiotherapy in locally advanced cervical cancer with large tumours", "J Gynecol Oncol 2024;35(1):e10", "10.3802/jgo.2024.35.e10", [
    "Randomised, 146 patients.",
    "Complete response 87.7% vs 67.6%, p&lt;0.001; 2-year OS 89% vs 79%, p=0.017; recurrence or distant metastasis 4.1% vs 7.4%, p=0.021.",
    "Conclusion: induction may raise response and survival; small trial, short follow-up."])

ANDRADE = T("Induction chemotherapy (Andrade 2025)", "systematic review and meta-analysis", 40408847, "Andrade MO, Al-Alam OCM, Kim HJS, et al.",
    "Induction chemotherapy followed by chemoradiotherapy for locally advanced cervical cancer: systematic review and meta-analysis", "Cancer Treat Rev 2025;138:102959", "10.1016/j.ctrv.2025.102959", [
    "20 studies, 1543 patients having induction; five controlled studies pooled.",
    "Leaving out CIRCE (gemcitabine-cisplatin induction, Brazil): PFS HR 0.46 (95% CI 0.31-0.69); OS HR 0.68 (0.47-0.99), p=0.049. Two-year OS 84.1% with paclitaxel vs 72.2% with gemcitabine-based induction, p=0.022, and 84.8% vs 71.7% for induction of 6 weeks or less vs longer, p=0.003.",
    "Conclusion: the benefit was seen with a platinum-paclitaxel doublet given within 6 weeks."], tags=MA)

IND_MA = E("Other induction meta-analyses", "neoadjuvant chemotherapy before chemoradiation vs chemoradiation alone", [
    ("Sibarani 2025, seven studies, 1638 patients:", ["Complete response 77% vs 70.9%, OR 1.23 (95% CI 0.40-3.83); PFS HR 0.94 (0.53-1.69); OS HR 1.07 (0.56-2.03); toxicity similar.", "Asian Pac J Cancer Prev 2025;26(8):2793-2802. " + PL("Neoadjuvant chemotherapy plus concurrent chemoradiation versus concurrent chemoradiation alone in locally advanced cervical cancer", "Sibarani", 2025, pmid=40849695, doi="10.31557/APJCP.2025.26.8.2793") + "."]),
    ("Yeshe 2024, eight articles, paclitaxel-cisplatin induction only:", ["RR for 5-year OS 1.20 (1.10-1.32) and 5-year PFS 1.39 (1.25-1.55), favouring induction; toxicity similar.", "J Radiat Res 2024;65(6):733-743. " + PL("Neoadjuvant chemotherapy with paclitaxel-cisplatin plus concurrent chemoradiotherapy for locally advanced cervical cancer", "Yeshe", 2024, pmid=39373027, doi="10.1093/jrr/rrae073") + "."]),
], read=[("Sibarani abstract", "https://pubmed.ncbi.nlm.nih.gov/40849695/"), ("Yeshe abstract", "https://pubmed.ncbi.nlm.nih.gov/39373027/")], tags=["Meta-analysis", "Abstract only"])

# ---------------------------------------------------------------- adjuvant / maintenance
OUTBACK = T("OUTBACK (ANZGOG 0902, 2011-2017)", "chemoradiation +/- adjuvant carboplatin-paclitaxel x4", 37080223, "Mileshkin LR, Moore KN, Barnes EH, et al.",
    "Adjuvant chemotherapy following chemoradiotherapy as primary treatment for locally advanced cervical cancer versus chemoradiotherapy alone (OUTBACK): an international, open-label, randomised, phase 3 trial", "Lancet Oncol 2023;24(5):468-482", "10.1016/S1470-2045(23)00147-X", [
    "Randomised, open-label, phase III, 926 enrolled, 919 eligible (463 adjuvant, 456 control), FIGO 2008 IB1 with positive nodes, IB2, II, IIIB or IVA. Chemoradiation 45-50.4 Gy with weekly cisplatin 40 mg/m2 and brachytherapy; adjuvant carboplatin AUC 5 with paclitaxel 155 mg/m2 every 3 weeks x4. Primary endpoint: OS at 5 years.",
    "Median follow-up 60 months. 5-year OS 72% (95% CI 67-76) vs 71% (66-75); HR 0.90 (0.70-1.17), p=0.81.",
    "Serious adverse events 30% vs 22%; grade 3-4 neutropenia 20% vs 8%.",
    "Conclusion: adjuvant carboplatin-paclitaxel after standard chemoradiation should not be given in unselected patients."])

GOTIC = T("GOTIC-002 (Japan, 2010-2018)", "tegafur-uracil maintenance for 2 years vs observation after chemoradiation", 40010135, "Hasegawa K, Nishio S, Yamamoto K, et al.",
    "Tegafur-uracil maintenance chemotherapy post-chemoradiotherapy for cervical cancer: Randomized trial", "Eur J Cancer 2025;219:115304", "10.1016/j.ejca.2025.115304", [
    "Randomised, phase III, 351 patients (173 vs 178), stage IB2-IVA, in complete or partial remission after chemoradiation. Primary endpoint: PFS.",
    "Median follow-up 3 years. 5-year PFS 62.0% vs 61.3%, HR 0.92, p=0.634; 5-year OS 76.1% vs 77.6%, HR 1.04, p=0.869. More adverse events, mostly mild or moderate (93.5% vs 73.9%).",
    "Conclusion: no benefit."])

FATIMA = T("Adjuvant chemotherapy after chemoradiation (Fatima 2026)", "systematic review and meta-analysis", 41518610, "Fatima E, Abdul Rehman K, Ur Rehman O, et al.",
    "Adjuvant chemotherapy after concurrent chemoradiotherapy in locally advanced cervical cancer: updated systematic review and meta-analysis", "J Chemother 2026;38(7):603-618", "10.1080/1120009X.2026.2613189", [
    "22 randomised and non-randomised studies, 7466 patients (effect sizes are not in the abstract).",
    "OS, PFS and distant control looked better with adjuvant chemotherapy over all studies, but not in the randomised trials alone, with more than three cycles or at 5 years. More haematological and gastrointestinal toxicity.",
    "Conclusion: any benefit is likely to be limited."], tags=MA)

MAMEDE = T("Network meta-analysis (Mamede 2026)", "all treatment strategies for stage IB2-IVA", 41265252, "Mamede I, Riya IJ, Piya IJ, et al.",
    "Adjuvant, neoadjuvant, and surgical treatments for locally advanced cervical cancer: Bayesian network meta-analysis", "Int J Gynecol Cancer 2026;36(1):102750", "10.1016/j.ijgc.2025.102750", [
    "47 randomised trials, 14,155 patients: chemoradiation, induction and adjuvant chemotherapy, RT alone, checkpoint inhibitors, surgery.",
    "OS: no significant differences between strategies; chemoradiation vs RT alone HR 0.84 (95% CrI 0.67-1.06). PFS: chemoradiation was better than RT alone and than induction chemotherapy followed by RT alone.",
    "Conclusion: chemoradiation remains the cornerstone; checkpoint inhibitor combinations are promising."], tags=["Network meta-analysis"])

# ---------------------------------------------------------------- chemoradiation vs RT
TATA3B = T("Tata Memorial, stage IIIB (2003-2011)", "RT with weekly cisplatin vs RT alone", 29423520, "Shrivastava S, Mahantshetty U, Engineer R, et al.",
    "Cisplatin Chemoradiotherapy vs Radiotherapy in FIGO Stage IIIB Squamous Cell Carcinoma of the Uterine Cervix: A Randomized Clinical Trial", "JAMA Oncol 2018;4(4):506-513", "10.1001/jamaoncol.2017.5179", [
    "Randomised, phase III, 850 patients (424 vs 426), FIGO IIIB squamous. 50 Gy in 25 fractions plus brachytherapy, with or without cisplatin 40 mg/m2 weekly. Primary endpoint: DFS.",
    "Median follow-up 88 months. 5-year DFS 52.3% vs 43.8%, HR 0.81 (95% CI 0.68-0.98), p=0.03; 5-year OS 54.0% vs 46.0%, HR 0.82 (0.68-0.98), p=0.04.",
    "More acute haematological toxicity with cisplatin.",
    "Conclusion: weekly cisplatin improves DFS and OS in stage IIIB disease."])

TRIAPINE = T("NRG-GY006", "chemoradiation +/- triapine (ribonucleotide reductase inhibitor)", 40101606, "Leath CA 3rd, Deng W, Mell LK, et al.",
    "Incorporation of triapine (T) to cisplatin chemoradiation (CRT) for locally advanced cervical and vaginal cancer: Results from NRG-GY006, a phase III randomized trial", "Gynecol Oncol 2025;195:122-133", "10.1016/j.ygyno.2025.03.007", [
    "Randomised, open-label, phase III, 450 patients (448 eligible, 224 per arm), stage IB2, II, IIIB or IVA cervical cancer without para-aortic nodes (93%) or stage II-IV vaginal cancer. IMRT planned in 74%, HDR brachytherapy in 98%. Primary endpoint: OS.",
    "Median follow-up 28 months. Death HR 1.02 (95% CI 0.63-1.64); progression HR 1.02 (0.69-1.50). Grade 3-5 toxicity 49% vs 52%.",
    "Conclusion: triapine did not improve survival."])

TACO = E("TACO (KGOG 1027 / TGCS, Korea, Thailand and others)", "cisplatin 75 mg/m2 every 3 weeks x3 vs 40 mg/m2 weekly x6, with radiotherapy", [
    "Randomised, phase III superiority trial, 314 enrolled, 292 analysed (152 weekly, 140 three-weekly), stage IIB-IVA and some IB2. Primary endpoint: 3-year recurrence-free survival. Point A EQD2 82-85 Gy.",
    "Ryu SY, Nam BH, Kim MH, et al. ESMO Open 2026;11(4):106102. " + PL("Tri-weekly versus weekly cisplatin-based chemoradiation in locally advanced cervical cancer (TACO)", "Ryu", 2026, pmid=41812622, doi="10.1016/j.esmoop.2026.106102") + ".",
    "Median follow-up 49-50 months. Weekly vs three-weekly: 3-year recurrence-free survival 78.7% vs 84.1%, HR 0.71 (95% CI 0.39-1.32), p=0.28; 5-year OS 73.9% vs 72.7%, HR 1.10 (0.65-1.86), p=0.73.",
    "Grade 3-4 haematological toxicity 49.3% vs 30.4%, p&lt;0.001; gastrointestinal 6.6% vs 16.0%, p=0.005. All planned cycles completed 77.0% vs 85.7%.",
    "Conclusion: three-weekly cisplatin was not superior; it gave less haematological and more gastrointestinal toxicity.",
], read=[("full text (Ewha repository PDF)", "https://dspace.ewha.ac.kr/bitstream/2015.oak/275165/1/1-s2.0-S205970292600044X-main.pdf"), ("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/41812622/")])

# ---------------------------------------------------------------- other agents and platinum choice
NIMO = T("China, nimotuzumab (2026)", "chemoradiation +/- nimotuzumab 400 mg weekly x6", 43231484, "Jiang P, Zou L, Qu A, et al.",
    "Nimotuzumab added to chemoradiotherapy for locally advanced cervical squamous cell carcinoma: phase 3 randomised trial", "JAMA Netw Open 2026;9(12):e2650258", "10.1001/jamanetworkopen.2026.50258", [
    "Randomised, phase III, 286 patients (142 vs 144), squamous; cisplatin 40 mg/m2 weekly, external beam RT and brachytherapy.",
    "Median potential follow-up 37.4 months. 3-year PFS 87.0% vs 76.3%, HR 0.54 (95% CI 0.30-0.97), p=0.04; but HR 0.87 (0.45-1.66) with conditional censoring and 0.62 (0.35-1.09) under withdrawal assumptions. OS HR 1.03 (0.44-2.44). Response 90.1% vs 81.3%, p=0.03.",
    "Grade 3 or worse adverse events 58.2% vs 62.2%.",
    "Conclusion: the PFS gain depends on endpoint definition and assumptions and needs verification."])

NEDA = T("Nedaplatin vs cisplatin (Umemiya 2026)", "meta-analysis of concurrent chemoradiation trials", 41612081, "Umemiya M, Kou K, Inayama Y, et al.",
    "Nedaplatin versus cisplatin in concurrent chemoradiotherapy for cervical cancer: a systematic review and meta-analysis", "Int J Clin Oncol 2026;31(3):537-547", "10.1007/s10147-026-02968-6", [
    "17 randomised trials.",
    "3-year mortality RR 0.88 (95% CI 0.51-1.51); 1-year mortality RR 0.61 (0.40-0.93); renal toxicity RR 0.25 (0.20-0.31); less severe nausea and vomiting with nedaplatin.",
    "Conclusion: fewer adverse effects with similar outcomes; an option when cisplatin is not tolerated."], tags=MA)

LOBA_OLD = T("Lobaplatin in patients aged 65 and over (Hu 2026)", "lobaplatin 30 mg/m2 every 3 weeks x2 vs weekly cisplatin 40 mg/m2, with RT", 41381401, "Hu L, Li J, Du Y, et al.",
    "Lobaplatin versus cisplatin in concurrent chemoradiotherapy for elderly cervical cancer", "J Gynecol Oncol 2026;37(3):e33", "10.3802/jgo.2026.37.e33", [
    "Randomised, phase II, 64 patients (31 vs 33); 50.4 Gy in 28 fractions and brachytherapy 30 Gy in 5.",
    "2-year OS 90.7% vs 96.6%, p=0.558; response 93.5% vs 93.9%; chemotherapy completed by 83.9% vs 54.5%, p=0.011.",
    "Conclusion: similar efficacy in a small trial."], tags=P2)

GEM_SINGH = T("Bathinda, gemcitabine vs cisplatin (Singh 2022)", "weekly gemcitabine 150 mg/m2 vs cisplatin 35 mg/m2 with RT", 36412403, "Singh R, Singh Banipal RP, Goyal LD, et al.",
    "Cisplatin versus gemcitabine with concurrent radiotherapy in squamous cell carcinoma of the cervix", "J Cancer Res Ther 2022;18(6):1518-1524", "10.4103/jcrt.JCRT_1184_20", [
    "Randomised, 60 patients, stage IIB-IIIB. Complete response 86.7% (cisplatin) vs 73.3% (gemcitabine); more haematological toxicity with gemcitabine, more grade 2 gastrointestinal toxicity with cisplatin."])

SOD = T("Superoxide dismutase enemas (China, 2024)", "recombinant SOD enema during chemoradiation vs none", 38705489, "Zhu J, Li X, Huang M, et al.",
    "Recombinant human superoxide dismutase enemas for acute radiation-induced rectal injury during chemoradiotherapy for cervical cancer", "Int J Radiat Oncol Biol Phys 2024;120(3):720-729", "10.1016/j.ijrobp.2024.04.070", [
    "Randomised, phase III, 14 centres, 283 patients (141 vs 142). Grade 2 or worse diarrhoea 24.1% vs 53.6%; mean days with diarrhoea 3.5 vs 14.8, p&lt;0.001."])

GCSF = T("Long-acting G-CSF prophylaxis (China, 2024)", "PEG-rhG-CSF during weekly platinum chemoradiation vs rescue G-CSF", 39543536, "Chen H, Ma Y, Wang D, et al.",
    "PEG-rhG-CSF prophylaxis during weekly concurrent chemoradiotherapy for cervical cancer: a randomised trial", "BMC Cancer 2024;24(1):1405", "10.1186/s12885-024-13148-y", [
    "Randomised, three arms of 60. Radiotherapy delayed in 10.0% and 13.8% with prophylaxis vs 31.7%, p=0.006; platinum dose reduced in 6.7% and 5.2% vs 30.0%, p&lt;0.001; 3-year PFS 89.8%, 94.1% and 84.9%, p=0.178."])

# ---------------------------------------------------------------- hyperthermia
DDHT = E("Dutch Deep Hyperthermia Trial (1990-1996)", "radiotherapy +/- weekly deep hyperthermia, 12-year results", [
    "Randomised, 114 patients with locoregionally advanced cervical cancer (part of a trial that also took bladder and rectal cancer), median RT dose 68 Gy, no chemotherapy. Primary endpoint: local control.",
    "First report: van der Zee J, Gonzalez Gonzalez D. The Dutch Deep Hyperthermia Trial: results in cervical cancer. Int J Hyperthermia 2002;18(1):1-12. " + PL("The Dutch Deep Hyperthermia Trial: results in cervical cancer", "van der Zee", 2002, pmid=11820462, doi="10.1080/02656730110091919") + ". Update: Franckena M, Stalpers LJ, Koper PC, et al. Long-term improvement in treatment outcome after radiotherapy and hyperthermia in locoregionally advanced cervix cancer: an update of the Dutch Deep Hyperthermia Trial. Int J Radiat Oncol Biol Phys 2008;70(4):1176-1182. " + PL("Long-term improvement in treatment outcome after radiotherapy and hyperthermia in locoregionally advanced cervix cancer", "Franckena", 2008, pmid=17881144, doi="10.1016/j.ijrobp.2007.07.2348") + ".",
    ("RT vs RT with hyperthermia:", ["Complete response 57% vs 83%, p=0.003.", "3 years: local control 41% vs 61%; OS 27% vs 51%, p=0.009.", "12 years: local control 37% vs 56%, p=0.01; OS 20% vs 37%, p=0.03; late toxicity similar."]),
    "Conclusion: lasting gain in control and survival without more late toxicity; proposed for patients who cannot have chemotherapy.",
], read=[("2002 abstract", "https://pubmed.ncbi.nlm.nih.gov/11820462/"), ("2008 abstract", "https://pubmed.ncbi.nlm.nih.gov/17881144/")], tags=["Abstract only"])

IAEA_HT = T("IAEA multicentre hyperthermia trial", "radiotherapy +/- capacitive hyperthermia weekly (at least 5 sessions)", 15629605, "Vasanthan A, Mitsumori M, Park JH, et al.",
    "Regional hyperthermia combined with radiotherapy for uterine cervical cancers: a multi-institutional prospective randomized trial of the international atomic energy agency", "Int J Radiat Oncol Biol Phys 2005;61(1):145-153", "10.1016/j.ijrobp.2004.04.057", [
    "Randomised, 110 patients, external beam RT and brachytherapy; median follow-up 466 days.",
    "No difference in local control (p=0.58) or survival (p=0.19); survival was worse with hyperthermia in stage IIB (p=0.016). Acute grade 2-3 toxicity 18% vs 4%, p=0.01.",
    "Conclusion: no benefit from adding hyperthermia."])

# ---------------------------------------------------------------- anaemia, hypoxia, immunomodulator
EPO_STR = T("Epoetin beta (Strauss 2008, Germany)", "chemoradiation +/- epoetin beta", 17645506, "Strauss HG, Haensgen G, Dunst J, et al.",
    "Effects of anemia correction with epoetin beta in patients receiving radiochemotherapy for advanced cervical cancer", "Int J Gynecol Cancer 2008;18(3):515-524", "10.1111/j.1525-1438.2007.01032.x", [
    "Randomised, 74 patients (34 vs 40), stage IIB-IVA; stage 1 of a two-stage design.",
    "Haemoglobin rose by 1.3 g/dL vs a fall of 0.7 g/dL. No difference in progression or relapse (29.4% vs 32.5% with events), OS (deaths 23.5% vs 12.5%, p=0.22) or complete response (53% vs 58%)."])
EPO_GUP = T("Epoetin beta (Gupta 2009, Lucknow)", "chemoradiation +/- epoetin beta and oral iron", 18981719, "Gupta S, Singh PK, Bisth SS, et al.",
    "Role of recombinant human erythropoietin in patients of advanced cervical cancer treated by chemoradiotherapy", "Cancer Biol Ther 2009;8(1):13-17", "10.4161/cbt.8.1.7089", [
    "Randomised, 120 patients (60 per arm), stage IIB-IIIB, haemoglobin 9.5-12.5 g/dL. Haemoglobin +1.55 vs -1.50 g/dL, fewer transfusions, better quality of life; no difference in OS or DFS and no thromboembolic events seen."])
SANAZOLE = T("Sanazole AK-2123 (Huilgol 2002, India)", "RT +/- the hypoxic cell sensitiser sanazole", 12789723, "Huilgol NG, Dobrowsky W, Tatsuzaki H, et al.",
    "Sanazole as a sensitizer of hypoxic cells with radical radiation in the treatment of advanced cancer of cervix an Indian experience", "Indian J Cancer 2002;39(2):39-44", None, [
    "Randomised, 98 patients (49 per arm), one country's part of a multicentre trial; 50 Gy and 20 Gy intracavitary.",
    "Complete response 71.4% vs 42.9%; 2-year OS 72.2% vs 32.4%. Neuropathy mostly transient."])
Z100 = T("Z-100 (JGOG, Japan)", "RT or chemoradiation with the immunomodulator Z-100 vs placebo", 24569914, "Sugiyama T, Fujiwara K, Ohashi Y, et al.",
    "Phase III placebo-controlled double-blind randomized trial of radiotherapy for stage IIB-IVA cervical cancer with or without immunomodulator Z-100: a JGOG study", "Ann Oncol 2014;25(5):1011-1017", "10.1093/annonc/mdu057", [
    "Randomised, double-blind, phase III, 249 patients, stage IIB-IVA squamous; analysed early because deaths were fewer than expected.",
    "5-year OS 75.7% (95% CI 66.4-82.8) vs 65.8% (56.2-73.8); HR 0.65 (0.40-1.04), p=0.07. No difference in recurrence-free survival or side effects.",
    "Conclusion: a trend only."])

# ---------------------------------------------------------------- chemoradiation vs RT, further trials (records read 25 Dec 2026, second round)
CRT_SMALL = GRP("Further chemoradiation vs RT trials", "cisplatin with RT vs RT alone", [
    ("Campinas, Brazil (Zuliani 2014)", 24449243, "Zuliani AC, Esteves SC, Teixeira LC, et al.", "Concomitant cisplatin plus radiotherapy and high-dose-rate brachytherapy versus radiotherapy alone for stage IIIB epidermoid cervical cancer: a randomized controlled trial", "J Clin Oncol 2014;32(6):542-547", "10.1200/JCO.2013.50.1205",
     ["147 patients (72 vs 75), stage IIIB squamous. Disease-free interval HR 0.52 (95% CI 0.29-0.93), p=0.02; OS HR 0.67 (0.38-1.17), p=0.16; non-haematological and late toxicity similar."]),
    ("Lucknow (Srivastava 2013)", 23710586, "Srivastava K, Paul S, Chufal KS, et al.", "Concurrent chemoradiation versus radiotherapy alone in cervical carcinoma: A randomized phase III trial", "Asia Pac J Clin Oncol 2013;9(4):349-356", "10.1111/ajco.12078",
     ["305 patients (155 vs 150), stage IB-IVA, telecobalt, cisplatin 40 mg/m2 weekly x5; median follow-up 34 months. 2-year locoregional relapse-free survival 54% vs 55%, p=0.624; 2-year OS 60% vs 58%, p=0.9. The authors hold that RT alone stays a valid option where disease is advanced and supportive care limited."]),
    ("Harbin (Li 2014)", 25245218, "Li Z, Yang S, Liu L, et al.", "A comparison of concurrent chemoradiotherapy and radiotherapy in Chinese patients with locally advanced cervical carcinoma: a multi-center study", "Radiat Oncol 2014;9:212", "10.1186/1748-717X-9-212",
     ["192 patients (96 per arm), squamous, cisplatin 20 mg/m2 for 5 days. Response 67% vs 53%; median OS 68 vs 61 months, p=0.009; median PFS 62 vs 51 months, p=0.025; toxicity comparable."]),
])
GEM_AGOG = T("AGOG (Taiwan, 2009-2013)", "weekly cisplatin +/- gemcitabine with RT, no adjuvant chemotherapy", 25827291, "Wang CC, Chou HH, Yang LY, et al.",
    "A randomized trial comparing concurrent chemoradiotherapy with single-agent cisplatin versus cisplatin plus gemcitabine in patients with advanced cervical cancer: An Asian Gynecologic Oncology Group study", "Gynecol Oncol 2015;137(3):462-467", "10.1016/j.ygyno.2015.03.046", [
    "Randomised, phase III, 74 patients (37 per arm), stage III-IVA or I-II with positive nodes; cisplatin 40 mg/m2 with or without gemcitabine 125 mg/m2 weekly x6. Closed at an interim analysis because the curves were superimposable.",
    "Cisplatin vs doublet: 3-year PFS 65.1% vs 71.0%, p=0.71; 3-year OS 74.1% vs 85.9%, p=0.89, with the curves crossing at 5 years. More neutropenia (p=0.028) and thrombocytopenia (p=0.001) with the doublet.",
    "Conclusion: gemcitabine in the concurrent phase alone gave no substantial gain, with limited power."])
TIRA = T("GOG 219 (GOG / NCIC, 2006-2009)", "cisplatin chemoradiation +/- the hypoxic cell cytotoxin tirapazamine", 24395863, "DiSilvestro PA, Ali S, Craighead PS, et al.",
    "Phase III randomized trial of weekly cisplatin and irradiation versus cisplatin and tirapazamine and irradiation in stages IB2, IIA, IIB, IIIB, and IVA cervical carcinoma limited to the pelvis: a Gynecologic Oncology Group study", "J Clin Oncol 2014;32(5):458-464", "10.1200/JCO.2013.51.4265", [
    "Randomised, phase III, 402 patients (387 evaluable), stage IB2-IVA limited to the pelvis; stopped short of target for lack of drug supply. Primary endpoint: PFS.",
    "Median follow-up 28.3 months. Tirapazamine vs control: 3-year PFS 63.0% vs 64.4%, p=0.79; 3-year OS 70.5% vs 70.6%, p=0.83.",
    "Conclusion: not superior, with fewer events than planned; tolerable at a reduced starting dose."])
VINO = T("Oral vinorelbine (INCan Mexico, 2013)", "weekly oral vinorelbine 60 mg/m2 vs cisplatin 40 mg/m2 with RT in aged or comorbid patients", 23694982, "Coronel JA, Cetina LC, Cantu D, et al.",
    "A randomized comparison of cisplatin and oral vinorelbine as radiosensitizers in aged or comorbid locally advanced cervical cancer patients", "Int J Gynecol Cancer 2013;23(5):884-889", "10.1097/IGC.0b013e3182915c69", [
    "Randomised, 39 patients (19 vs 20), aged 65 or over, or diabetic and hypertensive at any age; median point A dose 80.8 Gy.",
    "Median follow-up 16 months: no difference in PFS or OS; a median of 5 cycles in both arms.",
    "Conclusion: both can be given safely; too small to show non-inferiority."])
NAGY = T("Cluj, two cisplatin schedules (Nagy 2012, Romania)", "cisplatin 20 mg/m2 x5 days every 21 days vs 40 mg/m2 weekly, with RT", 23070071, "Nagy VM, Ordeanu C, Coza O, et al.",
    "Randomized phase 3 trial comparing 2 cisplatin dose schedules in 326 patients with locally advanced squamous cell cervical carcinoma: long-term follow-up", "Int J Gynecol Cancer 2012;22(9):1538-1544", "10.1097/IGC.0b013e318270590a", [
    "Randomised, phase III, single centre, 326 patients (164 vs 162), stage IIB-IIIB squamous, 2003-2005; external beam RT with a cervical boost by arc technique or medium-dose-rate brachytherapy.",
    "5-day vs weekly, 5 years: OS 78% vs 72%, p=0.14; DFS 73% vs 69%, p=0.09; local relapse-free survival 87% vs 77%, p&lt;0.01; distant failure 13% vs 13%.",
    "Conclusion: the 5-day schedule gave better local control and was less toxic."])
RYU2011 = T("Korea, weekly vs three-weekly cisplatin (Ryu 2011)", "cisplatin 40 mg/m2 weekly x6 vs 75 mg/m2 every 3 weeks x3, with RT", 21840137, "Ryu SY, Lee WM, Kim K, et al.",
    "Randomized clinical trial of weekly vs. triweekly cisplatin-based chemotherapy concurrent with radiotherapy in the treatment of locally advanced cervical cancer", "Int J Radiat Oncol Biol Phys 2011;81(4):e577-581", "10.1016/j.ijrobp.2011.05.002", [
    "Randomised, open-label, 104 patients, stage IIB-IVA; the forerunner of the TACO trial.",
    "5-year OS 66.5% vs 88.7%; HR 0.375 (95% CI 0.154-0.914), p=0.03, favouring three-weekly. Grade 3-4 neutropenia 39.2% vs 22.6%, p=0.03; compliance 86.3% vs 92.5% (not significant).",
    "Conclusion: three-weekly cisplatin looked more effective; the larger TACO trial did not confirm it."])
PLAT_MA = GRP("Weekly vs three-weekly cisplatin", "meta-analyses", [
    ("Chen 2017, five randomised trials", 27984377, "Chen X, Zou H, Li H, et al.", "Weekly Versus Triweekly Cisplatin-Based Chemotherapy Concurrent With Radiotherapy in the Treatment of Cervical Cancer: A Meta-Analysis", "Int J Gynecol Cancer 2017;27(2):344-349", "10.1097/IGC.0000000000000883",
     ["Less haematological toxicity with weekly cisplatin; no difference in compliance, recurrence or survival (no effect sizes in the abstract)."]),
    ("Hu 2012, seven studies", 23167332, "Hu Y, Cai ZQ, Su XY.", "Concurrent weekly cisplatin versus triweekly cisplatin with radiotherapy in the treatment of cervical cancer: a meta-analysis result", "Asian Pac J Cancer Prev 2012;13(9):4301-4304", "10.7314/apjcp.2012.13.9.4301",
     ["Same finding: less haematological toxicity with weekly cisplatin, no difference in PFS or OS."]),
], tags=MA)
PETRELLI = T("Cisplatin doublets vs cisplatin alone (Petrelli 2014)", "meta-analysis, concurrent with RT", 24793000, "Petrelli F, De Stefani A, Raspagliesi F, et al.",
    "Radiotherapy with concurrent cisplatin-based doublet or weekly cisplatin for cervical cancer: a systematic review and meta-analysis", "Gynecol Oncol 2014;134(1):166-171", "10.1016/j.ygyno.2014.04.049", [
    "Four randomised and four retrospective studies, 1500 patients.",
    "Doublet vs weekly cisplatin: death OR 0.65 (95% CI 0.51-0.81), p=0.0002; progression OR 0.71 (0.55-0.91), p=0.006; locoregional relapse OR 0.64 (0.47-0.89), p=0.008.",
    "Conclusion: doublets were associated with better survival; half of the studies were not randomised."], tags=MA)
RADCHOC = T("RADCHOC (Netherlands)", "radiotherapy with hyperthermia vs radiotherapy with cisplatin", 26897513, "Lutgens LC, Koper PC, Jobsen JJ, et al.",
    "Radiation therapy combined with hyperthermia versus cisplatin for locally advanced cervical cancer: Results of the randomized RADCHOC trial", "Radiother Oncol 2016;120(3):378-382", "10.1016/j.radonc.2016.02.010", [
    "Randomised, open-label, multicentre; closed early with 87 of 376 planned patients (43 chemoradiation, 44 hyperthermia), bulky or stage III and above. Primary endpoint: event-free survival.",
    "Median follow-up 7.1 years. Events 33% (chemoradiation) vs 35% (hyperthermia), HR 1.15 (95% CI 0.56-2.36), p=0.7; pelvic recurrence-free survival HR 0.94 (0.36-2.44); OS HR 1.04 (0.48-2.23). Grade 3 or worse late toxicity 6 vs 5 patients.",
    "Conclusion: outcomes looked comparable, on a quarter of the intended accrual."])
SMALL_REG = [
    ("Beirut, weekly paclitaxel 50 mg/m2 vs cisplatin 40 mg/m2 (Geara 2010)", 20863389, "Geara FB, Shamseddine A, Khalil A, et al.", "A phase II randomized trial comparing radiotherapy with concurrent weekly cisplatin or weekly paclitaxel in patients with advanced cervical cancer", "Radiat Oncol 2010;5:84", "10.1186/1748-717X-5-84",
     ["Phase II, 31 patients, median follow-up 46 months. Recurrence 53% (paclitaxel) vs 44%; 5-year survival 43% vs 54%. No advantage for paclitaxel."]),
    ("Khon Kaen, cisplatin 20 vs 40 mg/m2 weekly (Punushapai 2010)", 20593957, "Punushapai U, Yuenyao P, Chumworathayi B, et al.", "Weekly cisplatin 20 mg/m2 in patients with carcinoma of cervix receiving pelvic radiotherapy at Srinagarind Hospital: a randomized controlled trial", "Asian Pac J Cancer Prev 2010;11(1):201-207", None,
     ["140 patients. Complete response 97.1% (20 mg/m2) vs 98.6%; unplanned interruptions 7.1% vs 18.6%, p=0.02; less acute toxicity. No long-term results."]),
    ("Jiangxi, liposomal vs standard paclitaxel, both with platinum (Zeng 2011)", 22093629, "Zeng SY, Li L, Zhong ML, et al.", "A randomized controlled trial of two chemotherapy regimens (paclitaxel liposome combined with platinum and paclitaxel combined with platinum) in concurrent chemoradiotherapy for cervical carcinoma", "Zhonghua Zhong Liu Za Zhi 2011;33(7):517-519", None,
     ["162 patients (91 vs 71). Response 89.0% vs 90.1%, 1-year survival 89.2% vs 91.4%; less rash, gastrointestinal and marrow toxicity with the liposomal form."]),
    ("Jingzhou, docetaxel-cisplatin (Ke 2012)", 22524834, "Ke QH, Zhou SQ, Du W, et al.", "Early efficacy of taxotere and cisplatin chemo-radiotherapy for advanced cervical cancer", "Asian Pac J Cancer Prev 2012;13(2):617-619", "10.7314/apjcp.2012.13.2.617",
     ["56 patients, RT with weekly cisplatin 20 mg/m2 and docetaxel 35 mg/m2 vs RT alone. Complete response 64.3% vs 32.1%."]),
    ("Shimla, cisplatin-fluorouracil (Negi 2010)", 20622362, "Negi RR, Gupta M, Kumar M, et al.", "Concurrent chemoradiation in locally advanced carcinoma cervix patients", "J Cancer Res Ther 2010;6(2):159-166", "10.4103/0973-1482.65240",
     ["102 patients (50 vs 52), cobalt, chemoradiation vs RT alone. Complete response 30 of 50 vs 26 of 52; no benefit seen."]),
    ("Jingzhou, recombinant endostatin (Ke 2012)", 22631672, "Ke QH, Zhou SQ, Huang M, et al.", "Early efficacy of Endostar combined with chemoradiotherapy for advanced cervical cancers", "Asian Pac J Cancer Prev 2012;13(3):923-926", "10.7314/apjcp.2012.13.3.923",
     ["52 patients, chemoradiation with or without endostatin. Response 96.2% vs 76.9%; 1-year survival 100% vs 84.6%."]),
]

ADJ_MA = GRP("Adjuvant or consolidation chemotherapy: earlier meta-analyses", "after definitive chemoradiation", [
    ("Horeweg 2022, eight studies, 2150 patients", 35189325, "Horeweg N, Mittal P, Gradowska PL, et al.", "Adjuvant Systemic Therapy after Chemoradiation and Brachytherapy for Locally Advanced Cervical Cancer: A Systematic Review and Meta-Analysis", "Crit Rev Oncol Hematol 2022;172:103638", "10.1016/j.critrevonc.2022.103638",
     ["Two randomised trials, the rest mostly retrospective. OS HR 0.78 (95% CI 0.45-1.33); PFS HR 0.85 (0.65-1.10); signs of publication bias."]),
    ("Cerina 2022, five randomised trials including OUTBACK", 35892984, "Cerina D, Boraska Jelavic T, Buljubasic Franic M, et al.", "Is There a Place for Adjuvant Chemotherapy in the Treatment of Locally Advanced Cervical Cancer?", "Curr Oncol 2022;29(8):5223-5237", "10.3390/curroncol29080415",
     ["OS HR 0.95 (95% CI 0.75-1.20)."]),
    ("Zhong 2022, four studies, 1659 patients", 35148230, "Zhong L, Li K, Song L, et al.", "The effect of consolidation chemotherapy after concurrent chemoradiation on the survival of patients with locally advanced cervical cancer: a systematic review and meta-analysis", "J Obstet Gynaecol 2022;42(5):830-837", "10.1080/01443615.2021.2012437",
     ["OS HR 0.78 (95% CI 0.69-0.88), PFS HR 0.80 (0.73-0.87); grade 3-4 marrow suppression OR 15.85 (9.48-26.5)."]),
], tags=MA)
ACTLACC = T("ACTLACC (Thailand)", "chemoradiation +/- carboplatin-paclitaxel every 4 weeks x3", 34582670, "Tovanabutra C, Asakij T, Rongsriyam K, et al.",
    "Long-Term Outcomes and Sites of Failure in Locally Advanced, Cervical Cancer Patients Treated by Concurrent Chemoradiation with or without Adjuvant Chemotherapy: ACTLACC Trial", "Asian Pac J Cancer Prev 2021;22(9):2977-2985", "10.31557/APJCP.2021.22.9.2977", [
    "Randomised, phase III, 259 evaluated, FIGO IIB-IVA without enlarged para-aortic nodes; weekly cisplatin with RT.",
    "Median follow-up 40.9 months. Systemic failure 13.2% (chemoradiation) vs 6.9% (with adjuvant chemotherapy), p=0.094; locoregional failure 13.2% vs 21.5%, p=0.076; 5-year PFS and OS not different.",
    "Conclusion: no survival benefit."])
WANGB = T("Induction before RT or chemoradiation (Wang 2021)", "meta-analysis of randomised trials", 33389099, "Wang B, Tan Y, Yang X, et al.",
    "Survival outcomes of neoadjuvant chemotherapy strategies versus concurrent chemoradiation in locally advanced cervical cancer: meta-analysis of randomised trials", "Arch Gynecol Obstet 2021;304(2):485-493", "10.1007/s00404-020-05916-5", [
    "Randomised trials up to 2020, before INTERLACE.",
    "Chemoradiation was better than chemotherapy followed by RT alone: OS HR 1.25 (95% CI 1.02-1.54), p=0.034."], tags=MA)

# ---------------------------------------------------------------- second reading (records read through NCBI on 25 December 2026)
NMA_MORE = M("Network and pooled meta-analyses of treatment strategies", "randomised trials, stage IB2-IVA", [
    ("Petrelli 2025, phase III trials", 40086103, "OS: pembrolizumab with chemoradiation HR 0.67 (95% CI 0.50-0.90); induction carboplatin-paclitaxel then chemoradiation HR 0.60 (0.40-0.90); RT with cisplatin and fluorouracil HR 0.66 (0.44-0.99)."),
    ("Qiao 2022, 24 trials, 6636 patients", 35372073, "Chemoradiation, with or without adjuvant chemotherapy, ranked best of nine strategies. PFS, with vs without adjuvant chemotherapy: OR 0.60 (0.38-0.96)."),
    ("Datta 2019, 59 trials, 9894 patients", 30391522, "No surgical trials. Hyperthermia with RT, hyperthermia with chemoradiation, and chemoradiation with 3-weekly cisplatin ranked highest across control, survival and morbidity; credible intervals wide."),
    ("Datta 2017, 14 trials, 2445 patients", 28188016, "Chemoradiation vs RT alone, 95.7% stage IIB-IVA: complete response +10.2% (p=0.027), locoregional control +8.4% (p&lt;0.001), OS +7.5% (p&lt;0.001), grade 3-4 acute toxicity +10.4% (p&lt;0.001), late toxicity equal."),
    ("Suh 2025, six trials", 39858005, "Induction vs adjuvant chemotherapy around chemoradiation, indirect comparison: no difference in PFS or OS."),
], tags=["Network meta-analysis", "Meta-analysis"])
FACHINI = Q(33341239, "Stage IIIB, long-term report (Fachini 2021)", "RT with weekly cisplatin vs RT alone, up to 14 years", [
    "Randomised, 146 women with stage IIIB squamous cancer (72 chemoradiation, 74 RT alone); long-term report of the trial by Zuliani and colleagues.",
    "RT alone vs chemoradiation: OS HR 1.88 (95% CI 1.09-3.24); DFS HR 1.82 (1.07-3.08). Haemoglobin under 10 g/dL and Karnofsky under 90% were the strongest adverse factors.",
    "Conclusion: chemoradiation improved DFS and OS in stage IIIB."])
CIRCE = Q(31449470, "CIRCE", "cisplatin-gemcitabine x3 then chemoradiation vs chemoradiation alone", [
    "Randomised, phase II, 107 patients (55 vs 52), stage IIB-IVA or node-positive. Median follow-up 31.7 months.",
    "3-year PFS 40.9% (induction) vs 60.4%, HR 1.84 (95% CI 1.04-3.26), p=0.033; 3-year OS 60.7% vs 86.8%, HR 2.79 (1.29-6.01), p=0.006; complete response 56.3% vs 80.3%, p=0.008.",
    "Quality of life improved on most scales in both arms; sexual enjoyment, neuropathy and menopausal symptoms worsened.",
    "Conclusion: this induction regimen was not superior and possibly harmful."], tags=P2, also=[32321767])
NGUYEN = Q(35159111, "Cisplatin dose intensity before local treatment (Nguyen 2022)", "neoadjuvant chemotherapy, meta-analysis", [
    "22 randomised trials, 3632 patients, stage IB2-IVA.",
    "No OS benefit overall (heterogeneity 45%). With cisplatin over 72.5 mg/m2 every 3 weeks: RR of death 0.87, p&lt;0.05; over 105 mg/m2: RR 0.79, p&lt;0.05."], tags=MA)
ACT_MORE = M("Further adjuvant chemotherapy meta-analyses", "after chemoradiation", [
    ("Ma 2023, 15 trials, 4041 patients", 36889613, "Pooled PFS HR 0.81 (95% CI 0.67-0.96) and OS HR 0.69 (0.51-0.93), but no benefit when only randomised or larger trials were counted; more haematological toxicity."),
    ("Liu 2022, nine studies, 2732 patients", 36568251, "3-year OS HR 0.72 (0.44-1.17), PFS HR 0.78 (0.5-1.75); fewer local (RR 0.63) and distant (RR 0.64) recurrences, more grade 3-4 toxicity; not recommended."),
], tags=MA)
ACTLACC_2019 = Q(31074236, "ACTLACC, first report (Thailand, 2019)", "response and 3-year outcome", [
    "259 patients (129 chemoradiation, 130 with adjuvant paclitaxel-carboplatin), median follow-up 27.4 months.",
    "Complete response 94.1% vs 87.0%, p=0.154. With adjuvant chemotherapy: PFS HR 1.26 (95% CI 0.82-1.96), OS HR 1.42 (0.81-2.49); systemic recurrence 5.4% vs 10.1%, p=0.029."])
NEDA_RCT = M("Nedaplatin instead of cisplatin: two randomised trials", "with radiotherapy", [
    ("Yang 2022, phase III, 160 patients", 35994789, "Weekly nedaplatin 30 mg/m2 vs cisplatin, stage IB-IVA. 3-year OS HR 0.131 (95% CI 0.016-1.068), p=0.058; less vomiting, more liver enzyme rises."),
    ("He 2021, phase III, 68 patients", 35186715, "Stage IIB-IVA, two cycles; stopped early for severe haematological toxicity with nedaplatin (grade 3-4 neutropenia 19.4% vs 13%, thrombocytopenia 16.1% vs 4.3%); 1-year PFS and OS similar."),
])
DOUBLET = M("Platinum doublets vs single-agent platinum with RT", "meta-analyses", [
    ("Deng 2022, 17 studies, 4106 patients", 35440034, "OS HR 0.68 (95% CI 0.58-0.79), PFS HR 0.67 (0.58-0.77); neutropenia OR 4.92, diarrhoea OR 1.70, thrombocytopenia OR 2.87."),
    ("Ma 2019, seven randomised trials, 1503 patients", 31005286, "OS HR 0.75 (0.60-0.94), PFS HR 0.78 (0.65-0.94); grade 3-4 vomiting RR 3.19, thrombocytopenia RR 2.75."),
    ("Fu 2017, network meta-analysis of 19 cohort studies", 28079819, "Cisplatin-docetaxel had the highest response; cisplatin alone the lowest toxicity."),
], tags=MA)
CARBO = M("When cisplatin is contraindicated", "carboplatin and other options, meta-analyses", [
    ("Bacorro 2022, 20 studies", 35760651, "Mostly indirect comparisons. 5-year OS with chemoradiation 73% vs 58% with RT alone; with nodal boost 71% vs 56%; carboplatin chemoradiation 44% but better drug compliance."),
    ("Xue 2018, 12 studies, 1698 patients", 29996970, "Weekly carboplatin vs cisplatin: complete response OR 0.53 (95% CI 0.34-0.82); 3-year OS OR 0.70 (0.46-1.05); little grade 3 toxicity."),
], tags=MA)
KIDWAI = Q(37795405, "Weekly vs three-weekly cisplatin at 10 years (Nanda 2023)", "with radiotherapy, stage IIB-IIIB", [
    "Randomised, 212 patients (109 weekly, 103 three-weekly), 2007-2011; 45 Gy in 25 fractions plus brachytherapy.",
    "10-year OS 79.8% (weekly) vs 70.9%; DFS 76.1% vs 73.8%, not significantly different. DFS better when total cisplatin exceeded 250 mg (p=0.028)."])
W3W_MA = M("Weekly vs three-weekly cisplatin, further meta-analyses", "randomised trials", [
    ("Zhu 2020, eight randomised trials", 31895831, "No difference in overall recurrence or survival. Local recurrence higher with weekly dosing, OR 1.72 (95% CI 1.07-2.78); leukopenia lower, OR 0.57."),
    ("Zhu 2018, six randomised and two retrospective studies", 30034252, "Local recurrence OR 1.83 (1.12-3.01) with weekly dosing; survival not different. TACO, the phase III trial, is described above."),
], tags=MA)
ENDOSTAR = M("Endostar (recombinant endostatin) with chemoradiation", "two randomised phase II trials and meta-analyses", [
    ("Wu 2025, 120 patients", 41049580, "Complete response 68.3% vs 35.0%, p=0.001; 5-year distant metastasis-free survival 88.0% vs 67.0%, p=0.029 (the abstract's figures are given in reverse arm order); no difference in PFS or OS."),
    ("Lu 2022, 116 patients", 34544526, "2-year PFS 80.8% vs 63.5%, p=0.091; 2-year distant metastasis-free survival 86.0% vs 65.1%, p=0.031."),
    ("Maimaitiming 2022, 13 studies, 1057 patients", 36086700, "Response OR 3.88 (95% CI 2.77-5.45); no survival data."),
    ("Zou 2023, 12 randomised trials of antiangiogenic agents, 793 patients", 36494328, "Response OR 3.52; OS HR 0.56, p=0.03; more neutropenia and hypertension."),
], tags=["Randomised phase II", "Meta-analysis"])
NIMO_MA = Q(36263226, "Nimotuzumab with chemoradiation (Yuan 2022)", "meta-analysis of small randomised trials", [
    "Six randomised trials, 393 patients.", "Complete response RR 1.34 (95% CI 1.08-1.65); 3-year survival RR 1.27 (1.06-1.51); no added toxicity. The placebo-controlled phase III trial NOTABLE-306 is recruiting (460 patients planned)."], tags=MA)
METF = Q(36037303, "Metformin and hypoxia (Han 2022)", "chemoradiation +/- metformin, selected by hypoxia PET", [
    "Randomised, phase II, window-of-opportunity; stopped at 20 consented patients, 13 imaged.",
    "Hypoxic volume fell by 10.2 points with metformin and rose by 4.7 in controls, p=0.027. 2-year DFS 67% vs 33%, p=0.09."], tags=P2)
HT_CRT = Q(32179132, "Hyperthermia with chemoradiation (Wang 2020)", "chemoradiation +/- hyperthermia", [
    "Randomised, 2009-2013, stage IB-IV, 373 patients analysed per protocol.",
    "5-year OS 81.9% vs 72.3%, p=0.040; 5-year local relapse-free survival 86.8% vs 82.7%, not significant; toxicity similar.",
    "Conclusion: better OS with hyperthermia; the analysis was per protocol."])
HARIMA = Q(27418208, "Hyperthermia with chemoradiation (Harima 2016, Japan)", "chemoradiation +/- hyperthermia, five hospitals", [
    "Randomised, 101 patients, stage IB (bulky) to IVA, 2001-2015.",
    "5-year OS 77.8% vs 64.8%, DFS 70.8% vs 60.6%, local relapse-free survival 80.1% vs 71.0%, none significant; complete response 88% vs 77.6%, adjusted OR 3.99 (95% CI 1.02-15.67)."])
MEHT = Q(31216321, "Modulated electro-hyperthermia (Johannesburg)", "chemoradiation +/- mEHT, HIV-positive and HIV-negative women", [
    "Randomised, phase III, 210 randomised, 202 analysed at 6 months.",
    "6-month local disease-free survival 38.6% vs 19.8%, p=0.003; local control 45.5% vs 24.1%, p=0.003."], tags=["Early results only"])
HT_MA = M("Hyperthermia meta-analyses", "with RT or chemoradiation", [
    ("Yea 2021, two randomised trials of chemoradiation, 536 patients", 34477028, "5-year OS HR 0.67 (95% CI 0.47-0.96), p=0.03; local relapse-free survival HR 0.74 (0.49-1.12); toxicity not increased."),
    ("Datta 2016, six trials with RT alone, 427 patients", 27411568, "Complete response +22% and locoregional control +23% (both p&lt;0.001); survival +8.4%, not significant."),
], tags=MA)
HYST_AFTER = M("Hysterectomy after chemoradiation", "meta-analyses", [
    ("Cochrane review (Kokka 2022), 11 randomised trials, 2683 women", 35994243, ["Neoadjuvant chemotherapy with hysterectomy vs chemoradiation: death HR 0.94 (95% CI 0.76-1.16), two trials, 1253 women; 5-year DFS 57% vs 65.6%.", "Neoadjuvant chemotherapy with hysterectomy vs RT alone: death HR 0.71 (0.55-0.93), three trials, 571 women.", "Insufficient evidence that hysterectomy improves survival after RT or chemoradiation."]),
    ("Pergialiotis 2022, network meta-analysis, 14 studies, 2302 patients", 34548217, "No survival difference between any combination; hysterectomy added considerable perioperative morbidity."),
    ("Lu 2021, 14 studies", 33552278, "Better OS and DFS (DFS HR 0.72, 95% CI 0.56-0.93) only in retrospective studies, not in the two randomised trials; fewer recurrences, OR 0.61 (0.47-0.79)."),
], tags=MA)
U11 = Q(33293284, "Uterus-11 (international)", "laparoscopic surgical staging vs clinical staging before chemoradiation", [
    "Randomised, 255 patients (130 vs 125), 240 analysed, FIGO IIB-IVA. Median follow-up 90 months.",
    "33% were upstaged by surgery. DFS not different overall (p=0.084); in stage IIB better with surgical staging, HR 0.51 (95% CI 0.30-0.86), p=0.011; a post hoc analysis found better cancer-specific survival.",
    "Acute toxicity (240 patients): grade 3 nausea 6%, vomiting 3%, diarrhoea under 2%; extended-field RT was used about twice as often after surgical staging.",
    "Conclusion: no overall DFS difference; distant metastasis remained the main problem."], also=[26853333])
STAG_MA = M("Surgical vs imaging nodal staging", "meta-analyses", [
    ("Xu 2025, nine cohort studies, 2553 patients", 40619688, "PFS HR 0.94 (95% CI 0.73-1.22), OS HR 1.00 (0.74-1.35)."),
    ("Zhang 2024, four studies, 838 women", 38814195, "Node dissection before treatment: OS HR 1.11 (0.91-1.36)."),
    ("Delara 2020, five studies, 1112 patients", 33078589, "PFS HR 1.13 (0.73-1.74), OS HR 1.06 (0.66-1.69). Imaging of para-aortic nodes: sensitivity 33-62.5%, specificity 92-95.5%."),
    ("Bizzarri 2024, boost vs debulking of enlarged nodes, 11 studies", 38401353, "Estimated 3-year OS 77.8% with an RT boost vs 68.1% with debulking and RT, p=0.04; DFS not different."),
], tags=MA)
IVA_MA = Q(42034194, "Stage IVA treated with RT (Saini 2026)", "systematic review and meta-analysis", [
    "11 studies, 492 patients.", "OS 56.0% at 2 years, 45.9% at 3 and 34.8% at 5 (95% CI 26.4-43.3); 5-year DFS 30.9%; vesicovaginal or rectovaginal fistula 23.7% (12.9-34.6). Worse with nodal disease, hydronephrosis, rectal invasion, no brachytherapy, or total EQD2 under 80-85 Gy."], tags=MA)
IIIC_MA = Q(40836285, "Stage IIIC, surgery vs chemoradiation (Li 2025)", "meta-analysis of observational studies", [
    "Nine studies, 6793 patients.", "OS HR 0.77 (95% CI 0.58-1.04), DFS 0.68 (0.23-2.04); heterogeneity over 80%. Conclusion: no proven survival difference."], tags=MA)

GYN02 = Q(22234626, "GYNECO 02 (France, 2003-)", "hysterectomy vs none after complete response to chemoradiation", [
    "Randomised, phase III, stopped with 61 patients (31 vs 30), stage IB2 or II with clinical and radiological complete response.",
    "3-year event-free survival 72% with hysterectomy vs 89% without; 3-year OS 86% vs 97%; neither significant.",
    "Conclusion: no benefit seen from completion hysterectomy; the trial lacked power."])
S1_RCT = Q(26304854, "S-1 with cisplatin (Li 2016)", "chemoradiation with S-1 and cisplatin vs cisplatin alone", [
    "Randomised pilot, 72 patients.", "Median OS 75 vs 66 months, p=0.039; median PFS 66 vs 58 months, p=0.042; toxicity similar."])
IND_LATE = M("Induction chemotherapy before chemoradiation: latest pooled analyses", "randomised trials", [
    ("Lu Y 2026, 12 trials, 2609 patients", 41674984, "Complete response OR 2.06 (95% CI 1.27-3.34); 3-year survival not different; more leukopenia, OR 2.37."),
    ("Bao 2026, induction chemo-immunotherapy, 7 studies, 242 patients", 43156739, "Early single-arm data: response 87%, pathological complete response 39%."),
    ("Xu 2026, chemotherapy with PD-1 or PD-L1 inhibitors, three studies, 162 patients", 42894145, "Response 95.5%, pathological complete response 45.5%, grade 3 or worse events 35.5%."),
], tags=MA)

SMALL = GRP("Small concurrent-regimen trials", "randomised, with radiotherapy", SMALL_REG)
BU = "Cervix/Early_Stage_Bulky"
LAL = wiki(LA, "Locally advanced")
BOXES = [
    (LA, "after:Overview", "Checkpoint inhibitors with chemoradiation", "", [A18, CALLA, GY017, XIAO]),
    (LA, "after:Overview", "Chemotherapy before chemoradiation", "", [INTERLACE, LI_NACT, CIRCE, ANDRADE, WANGB, IND_MA, IND_LATE, NGUYEN]),
    (LA, "after:Overview", "Chemotherapy after chemoradiation", "", [OUTBACK, GOTIC, ACTLACC, ACTLACC_2019, FATIMA, ACT_MORE, ADJ_MA]),
    (LA, "after:Overview", "All strategies compared", "", [MAMEDE, NMA_MORE]),
    (LA, "after:RT_vs._Chemo-RT", "Newer and long-term trials", "", [TATA3B, FACHINI, CRT_SMALL]),
    (LA, "after:Chemo-RT:_various_chemo_combinations", "Cisplatin schedule", "", [TACO, RYU2011, NAGY, KIDWAI, PLAT_MA, W3W_MA]),
    (LA, "after:Chemo-RT:_various_chemo_combinations", "Other drugs, doublets and cisplatin-ineligible patients", "", [TRIAPINE, NEDA, NEDA_RCT, LOBA_OLD, GEM_SINGH, GEM_AGOG, VINO, S1_RCT, SMALL, PETRELLI, DOUBLET, CARBO]),
    (LA, "after:Chemo-RT:_various_chemo_combinations", "Targeted and supportive drugs with chemoradiation", "", [NIMO, NIMO_MA, ENDOSTAR, Z100, SOD, GCSF]),
    (LA, "after:Hyperthermia", "Hyperthermia: long-term trials and meta-analyses", "", [DDHT, IAEA_HT, RADCHOC, HT_CRT, HARIMA, MEHT, HT_MA]),
    (LA, "after:Hypoxia", "Hypoxic sensitisers", "", [TIRA, SANAZOLE, METF]),
    (LA, "after:Anemia", "Erythropoietin", "", [EPO_STR, EPO_GUP]),
    (LA, "after:PET_Staging", "Surgical vs imaging staging of the nodes", "", [U11, STAG_MA]),
    (LA, "after:Long-Term_Outcome", "Stage IIIC and IVA", "", [IIIC_MA, IVA_MA]),
    (LA, "after:Review", "Hysterectomy after chemoradiation", "", [GYN02, HYST_AFTER]),
    (BU, "after:Primary_RT_vs._Pre-op_RT_+_Surgery", "Hysterectomy after chemoradiation", "Trials of definitive chemoradiation, with checkpoint inhibitors or induction chemotherapy, are on the " + LAL + " page.", [GYN02, HYST_AFTER]),
]
NAMES = {
    LA: ["KEYNOTE-A18 final survival", "CALLA", "NRG-GY017", "INTERLACE", "Li 2024 and CIRCE (induction)", "OUTBACK", "GOTIC-002", "ACTLACC", "TACO", "NRG-GY006 (triapine)", "nimotuzumab", "AGOG", "GOG 219", "Tata Memorial stage IIIB", "Dutch Deep Hyperthermia Trial 12-year results", "RADCHOC", "Uterus-11", "GYNECO 02", "meta-analyses of induction, adjuvant, cisplatin schedule, hyperthermia and staging"],
    BU: ["GYNECO 02", "meta-analyses of hysterectomy after chemoradiation"],
}
UNREADABLE = []
NO_RESULTS = ["C-CRAL and C-PACC", "JGOG1082"]
ORIGINAL_ERRORS = ["Locally advanced: KEYNOTE-A18 is given 529 patients; the trial randomised 1,060 and 529 is one arm", "Locally advanced: the 1977 Roswell Park hydroxyurea paper carries the PubMed number of the 1983 paper (6359885)"]
