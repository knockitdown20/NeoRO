"""Toxicity/Small_bowel and Toxicity/Rectum (December 2026 Toxicity update).

Source notes: /home/claude/notes/gi_bowel_rectum.md (research session December 2026). Figures are copied as the
notes give them; items marked NOT READ in the notes are left out. Defines pages() for scripts/gen_toxicity.py.
"""
from neoro_lib import E, S, G, HTML, a, pm, doi, wiki, tag
from tox_common import PL, GR, refs

SB = "Toxicity/Small_bowel"
RE = "Toxicity/Rectum"


# ---------------------------------------------------------------- Toxicity/Small_bowel
def small_bowel():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>IMRT vs older pelvic RT:</b> in NRG/RTOG 1203 (TIME-C), post-operative pelvic IMRT gave a smaller patient-reported decline in bowel function at week 5 than 4-field RT (EPIC bowel 18.6 vs 23.6 points; frequent diarrhoea 33.7% vs 51.9%); diarrhoea at 1 year was 5.8% vs 15.1%, and the difference had gone by 3 years. Physician-graded toxicity did not differ, and clinicians under-reported symptoms. In PARCER, image-guided IMRT lowered 3-year grade &ge;2 late GI toxicity from 42.4% to 21.1% (HR 0.46).</li>
<li><b>Dose-volume:</b> QUANTEC (2010) found that grade &ge;3 acute small-bowel toxicity follows a volume threshold: V15 under 120 cc when bowel loops are outlined, or V45 under 195 cc when the whole peritoneal space is outlined.</li>
<li><b>Drugs to prevent acute diarrhoea:</b> placebo-controlled phase III trials found no benefit from octreotide (NCCTG N00CA, RTOG 0315), sulfasalazine (Alliance N08C9, closed early with grade &ge;3 diarrhoea 26% vs 10%) or oral sucralfate (faecal incontinence 34% vs 16%). The 2018 Cochrane review found no high-quality evidence for any preventive measure other than conformal RT techniques.</li>
<li><b>Probiotics:</b> pooled data suggest less RT diarrhoea (Cochrane 2018 RR 0.43, low certainty, I2 91%; Liu 2017 RR 0.55), with high heterogeneity; MASCC/ISOO keeps a "suggestion for" Lactobacillus-containing probiotics (level III).</li>
</ul>""")

    quantec = E("QUANTEC (Kavanagh 2010, USA/Canada)", "dose-volume effects in the stomach and small bowel", [
        "Pooled review of published dose-volume data for acute and late small-bowel and stomach toxicity.",
        "Kavanagh BD, Pan CC, Dawson LA, et al. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S101-S107. "
        + PL("Radiation dose-volume effects in the stomach and small bowel", "Kavanagh", 2010, doi="10.1016/j.ijrobp.2009.05.071")
        + ". Page range not verified.",
        "The risk of grade &ge;3 acute small-bowel toxicity fits a threshold model: once the volume receiving a given dose passes a threshold, the risk rises. Limits given: V15 under 120 cc if individual bowel loops are outlined, or V45 under 195 cc if the entire peritoneal space where bowel could lie is outlined. The volume estimate depends on how the bowel is segmented.",
        "No predictive model was found for acute stomach toxicity. Late small-bowel and stomach toxicity probably relate to maximum dose and/or volume thresholds qualitatively similar to the acute ones.",
        "Risk factors: concurrent chemotherapy raises the risk of acute toxicity; earlier abdominal surgery raises the risk of late toxicity.",
        "The full-text tables (risk percentages, any point-dose limits for SBRT) were not read.",
    ], read=[("abstract (theMednet)", "https://www.themednet.org/publications/radiation-dose-volume-effects-in-the-stomach-and-small-bowel"),
             ("abstract summary (OSTI)", "https://www.osti.gov/biblio/21372137-radiation-dose-volume-effects-stomach-small-bowel")],
       tags=["Pooled review", "Read in abstract only"])

    timec = E("NRG Oncology/RTOG 1203 TIME-C (USA)", "pelvic IMRT vs standard 4-field RT after hysterectomy for cervical or endometrial cancer", [
        "Randomised phase III; 289 enrolled, 278 eligible: 4-field RT (149) vs IMRT (129); 45 or 50.4 Gy by physician choice; weekly cisplatin at physician discretion. Patient-reported outcomes (EPIC bowel and urinary domains, PRO-CTCAE, FACT-Cx) and physician-graded events (CTCAE v4). Primary endpoint: change in EPIC bowel score at week 5.",
        "Klopp AH, Yeung AR, Deshmukh S, et al. J Clin Oncol 2018;36(24):2538-2544. "
        + PL("Patient-reported toxicity during pelvic intensity-modulated radiation therapy: NRG Oncology-RTOG 1203", "Klopp", 2018, pmid=29989857, doi="10.1200/JCO.2017.77.4273") + ".",
        "Week 5, 4-field vs IMRT: mean decline in EPIC bowel score 23.6 vs 18.6 points (P = .048; effect size 0.26 SD); EPIC urinary decline 10.4 vs 5.6 (P = .03); frequent or almost constant diarrhoea 51.9% vs 33.7% (P = .01); antidiarrhoeal use 4 or more times daily 20.4% vs 7.8% (P = .04); frequent or almost constant faecal incontinence 9.3% vs 1.1% (P = .01); FACT-Cx additional concerns decline 4.9 vs 2.7 (P = .015); Trial Outcome Index 12.8 vs 8.8 (P = .06, not significant).",
        "Physician-reported: grade 3-4 adverse events 11.0% vs 16.4% (P = .28); grade &ge;2 GI events 22.1% vs 26.2% (P = .43), not significant. Acute bowel and urinary symptoms improved in both arms by 4-6 weeks after RT.",
        "Conclusion: from the patient's point of view, pelvic IMRT caused significantly less GI and urinary toxicity than standard RT.",
        ("Later report to 3 years (Yeung 2020): exploratory comparison of patient-reported (PRO-CTCAE) and clinician-reported (CTCAE) GI toxicity.", [
            "Yeung AR, Pugh SL, Klopp AH, et al. J Clin Oncol 2020;38(15):1685-1692. "
            + PL("Improvement in patient-reported outcomes with intensity-modulated radiotherapy (RT) compared with standard RT: a report from the NRG Oncology RTOG 1203 study", "Yeung", 2020, pmid=32073955, doi="10.1200/JCO.19.02381")
            + ". Median follow-up 37.8 months (range 0.33-66.2).",
            "IMRT vs 4-field, week 5: diarrhoea frequency 33.7% vs 51.9% (P = .01); faecal incontinence frequency 1.1% vs 9.3% (P = .01); faecal incontinence interference 4.4% vs 12.9% (P = .04); no difference in abdominal pain.",
            "1 year: diarrhoea frequency 5.8% vs 15.1% (P = .042); antidiarrhoeal use 2 or more times daily 4.6% vs 13.0% (P = .036). No significant differences at 4-6 weeks after RT or at 3 years.",
            "Clinician vs patient reporting (any grade / high grade): abdominal pain 35.6% vs 80.1% / 2.5% vs 21.6%; diarrhoea 75% vs 86.9% / 4.7% vs 43.2%; faecal incontinence 3.0% vs 52.5% / 0% vs 6.8%. Physician-reported toxicity did not differ between arms.",
            "PRO-CTCAE completion fell from 95.8% at baseline to 85.2% at week 5, 76.3% at 1 year and 52.5% at 3 years.",
            "Conclusion: patient reports showed fewer symptoms with IMRT while CTCAE grading showed no difference; clinicians under-report symptoms, and patient-reported outcomes should be strongly considered as primary toxicity endpoints. The abstract gives 278 eligible patients and the results section 279.",
        ]),
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6097832"),
             ("full text of 2020 report (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7238486")])

    parcer = E("PARCER (Tata Memorial, India)", "image-guided IMRT vs 3D-CRT after hysterectomy for cervical cancer", [
        "Open-label randomised phase III, 2011-2019; N=300: IG-IMRT (151) vs 3D-CRT (149), stratified by type of hysterectomy and concurrent chemotherapy; all 50 Gy in 25 fractions plus HDR vaginal brachytherapy 12 Gy in 2 fractions. Primary endpoint: 3-year grade &ge;2 late GI toxicity.",
        "Chopra S, et al. J Clin Oncol 2021 (online 10 September 2021). "
        + PL("Late toxicity after adjuvant conventional radiation versus image-guided intensity-modulated radiotherapy for cervical cancer (PARCER): a randomized controlled trial", "Chopra", 2021, doi="10.1200/JCO.20.02530")
        + ". Volume, pages and the author list beyond the first author not verified.",
        "Median follow-up 46 months (IQR 20-72).",
        "IG-IMRT vs 3D-CRT: 3-year grade &ge;2 late GI toxicity 21.1% (95% CI 14.7-29.7) vs 42.4% (33.7-52.3), HR 0.46 (0.29-0.73), P &lt; .001; grade &ge;3 late GI toxicity 2.9% (1.1-7.6) vs 15.5% (9.9-23.6), HR 0.22 (0.08-0.59), P &lt; .003. Any grade &ge;2 late toxicity 28.1% vs 48.9%, HR 0.50 (0.33-0.76), P &lt; .001; any grade &ge;3 4.0% vs 15.5%, HR 0.28 (0.12-0.66), P = .004.",
        "Patient-reported: less diarrhoea (P = .04), better appetite (P = .008) and fewer bowel symptoms (P = .002) with IG-IMRT; no difference in the time-by-treatment interaction.",
        "Disease outcomes did not differ (3-year pelvic relapse-free survival 81.8% vs 84%, HR 1.17, P = .55); the trial is also listed on the " + wiki("Cervix/Radiation_Technique", "cervix radiation technique page") + ".",
        "Conclusion: IG-IMRT reduced toxicity with no difference in disease outcomes.",
    ], read=[("news report of the JCO paper (ASCO Post)", "https://ascopost.com/articles/2021/09-september/does-adjuvant-image-guided-intensity-modulated-radiotherapy-for-cervical-cancer-lead-to-increased-rates-of-late-toxicity/"),
             ("abstract (OCRA Research Exchange)", "https://researchexchange.ocrahope.org/papers/jco-20-02530")],
       tags=["Secondary report only"])

    lin = E("Lin 2018 meta-analysis (China)", "IMRT vs 3D-CRT or 2D RT for definitive treatment of cervical cancer", [
        "6 studies (2 randomised, 1 prospective, 3 retrospective), 1,008 patients (350 IMRT, 658 3D-CRT or 2D RT).",
        "Lin Y, Chen K, Lu Z, et al. Radiat Oncol 2018 (published 14 September 2018). "
        + PL("Intensity-modulated radiation therapy for definitive treatment of cervical cancer: a meta-analysis", "Lin", 2018, doi="10.1186/s13014-018-1126-7")
        + ". Volume and article number not verified.",
        "IMRT vs comparator, OR (95% CI): acute GI grade 2 0.50 (0.28-0.89), p = 0.02; acute GI grade &ge;3 0.55 (0.32-0.95), p = 0.03; acute GI grade 1 1.05 (0.61-1.83), not significant. Acute GU grade 2 0.41 (0.2-0.84), p = 0.01; grade &ge;3 0.31 (0.14-0.67), p = 0.003. Chronic GI toxicity: no significant difference. Chronic GU grade &ge;3 0.09 (0.01-0.67), p = 0.02.",
        "3-year overall survival OR 2.41 (0.62-9.39), p = 0.21; disease-free survival OR 1.44 (0.69-3.01), p = 0.33, not significant.",
        "Conclusion: IMRT was not superior for survival but went with fewer acute GI and GU toxicities. Most included studies were small and non-randomised.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6137729")],
       tags=["Meta-analysis", "Mixed randomised and observational studies"])

    cochrane = E("Cochrane review (Lawrie 2018, UK)", "interventions to reduce acute and late GI effects of pelvic RT", [
        "92 randomised trials, over 10,000 participants (11 on RT technique, 14 on other aspects of RT delivery, 38 pharmacological, 29 non-pharmacological).",
        "Lawrie TA, Green JT, Beresford M, et al. Cochrane Database Syst Rev 2018;1:CD012529. "
        + PL("Interventions to reduce acute and late adverse gastrointestinal effects of pelvic radiotherapy for primary pelvic cancers", "Lawrie", 2018, pmid=29360138, doi="10.1002/14651858.CD012529.pub2") + ".",
        "IMRT vs 3D-CRT: acute GI toxicity RR 0.48 (0.26-0.88; 4 studies, 444 participants; low certainty); late grade 2+ GI toxicity RR 0.37 (0.21-0.65; 2 studies, 332; low certainty). Conformal (3D-CRT or IMRT) vs conventional RT: acute grade 2+ GI toxicity RR 0.57 (0.40-0.82; 2 studies, 307; high certainty); late grade 2+ RR 0.49 (0.22-1.09; 3 studies, 517; moderate certainty). Vaginal brachytherapy vs EBRT in early endometrial cancer: acute grade 2+ GI toxicity RR 0.02 (0.00-0.18; 1 study, 423; high certainty).",
        "Probiotics: acute grade 2+ RT diarrhoea RR 0.43 (0.22-0.82; 5 studies, 923; I2 = 91%; low certainty). High-fibre diet: GI symptom score mean difference 6.10 (1.71-10.49) and quality of life 20.50 (9.97-31.03) (1 study, 108; low certainty). Protein supplements: acute grade 2+ diarrhoea RR 0.23 (0.07-0.74; 1 study, 74; low). Dietary counselling: acute grade 2+ diarrhoea RR 0.04 (0.00-0.60; 1 study, 74; low); at 5 years RR 0.05 (0.00-0.78; 1 study, 61).",
        "Glutamine: high-certainty evidence that it does not prevent RT diarrhoea. Amifostine, sucralfate, corticosteroid enemas and aminosalicylates: low or very low certainty of benefit. Mesalazine and olsalazine may worsen GI symptoms (diarrhoea, rectal bleeding), and so may octreotide. Sucralfate may help treat acute rectal bleeding from RT, but its value as prevention is unclear. Pooled estimates for these drugs were not read.",
        "Conclusion: conformal techniques are an improvement on older techniques; no high-quality evidence supports any other preventive intervention studied.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6491191")], tags=["Systematic review", "Meta-analysis"])

    n00ca = E("NCCTG N00CA (Martenson 2008, USA)", "depot octreotide vs placebo to prevent acute diarrhoea during pelvic RT", [
        "Randomised, double-blind, placebo-controlled phase III; N=125 (octreotide 62, placebo 63), May 2002-October 2005; pelvic RT &ge;45 Gy at 1.7-2.1 Gy per day; octreotide 100 micrograms subcutaneously on day 1, then depot 20 mg intramuscularly on days 2 and 29, vs matching placebo. Primary endpoint: highest grade of diarrhoea during RT.",
        "Martenson JA, Halyard MY, Sloan JA, et al. J Clin Oncol 2008;26(32):5248-5253. "
        + PL("Phase III, double-blind study of depot octreotide versus placebo in the prevention of acute diarrhea in patients receiving pelvic radiation therapy: results of North Central Cancer Treatment Group N00CA", "Martenson", 2008, pmid=18768432, doi="10.1200/JCO.2008.17.1546") + ".",
        "Highest-grade diarrhoea, octreotide vs placebo: grade 0 18% vs 25%, grade 1 31% vs 32%, grade 2 31% vs 22%, grade 3 21% vs 21% (P = .64). Abdominal cramps numerically worse with octreotide (P = .053); rectal bleeding P = .30; tenesmus P = .32.",
        "Patient-reported: nocturnal bowel movements 70% vs 45% (P = .004); clustering 90% vs 69% (P = .004); blood with bowel movements 57% vs 35% (P = .01); mean number of bowel problems 5.2 vs 4.2 (P = .03); median quality of life 7.8 vs 7.7 (P = .29).",
        "Conclusion: octreotide did not reduce diarrhoea and some GI symptoms were worse; it is not indicated to prevent diarrhoea during pelvic RT. More placebo patients had had rectal surgery or rectal cancer.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2652088")])

    rtog0315 = E("RTOG 0315 (Zachariah 2010, USA)", "long-acting octreotide vs placebo to prevent diarrhoea during chemoradiation for rectal or anal cancer", [
        "Randomised, double-blind, placebo-controlled phase III; 233 randomised, 215 analysed (octreotide 109, placebo 106); octreotide 30 mg intramuscularly 4-7 days before RT and on day 22 (plus or minus 3). Primary endpoint grade 2-4 acute diarrhoea (CTCAE v3), changed from grade 3-4 after the first interim analysis.",
        "Zachariah B, Gwede CK, James J, et al. J Natl Cancer Inst 2010;102(8):547-556. "
        + PL("Octreotide acetate in prevention of chemoradiation-induced diarrhea in anorectal cancer: randomized RTOG trial 0315", "Zachariah", 2010, pmid=20339140, doi="10.1093/jnci/djq063") + ".",
        "Median follow-up 9.64 months.",
        "Placebo vs octreotide: grade 2-4 diarrhoea 49% vs 44% (P = .21); grade 3-4 27% vs 23% (P = .23); adjusted OR for grade 2-4 0.69 (0.39-1.22). No difference in hospitalisation (P = .55), use of other antidiarrhoeals (P = .67), changes to chemotherapy or RT, or patient-reported bowel function and quality of life (P .39-.54).",
        "Conclusion: prophylactic octreotide did not prevent or reduce chemoradiation diarrhoea and should not be used for this outside a trial.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2857801")])

    n08c9 = E("Alliance N08C9 (Miller 2016, USA)", "sulfasalazine vs placebo to prevent acute diarrhoea during pelvic RT", [
        "Randomised, double-blind, placebo-controlled phase III, closed early; 87 enrolled, 84 analysed (42 per arm), April 2011-May 2013; sulfasalazine 1000 mg orally twice daily vs placebo during RT and for 4 weeks after; pelvic RT 45.0-53.5 Gy, with or without 5-FU, capecitabine or oxaliplatin. Primary endpoint: worst diarrhoea (CTCAE v4) during RT and for 6 weeks after.",
        "Miller RC, Petereit DG, Sloan JA, et al. Int J Radiat Oncol Biol Phys 2016;95(4):1168-1174. "
        + PL("N08C9 (Alliance): a phase 3 randomized study of sulfasalazine versus placebo in the prevention of acute diarrhea in patients receiving pelvic radiation therapy", "Miller", 2016, pmid=27354129, doi="10.1016/j.ijrobp.2016.01.063") + ".",
        "Interim analysis (73 patients): grade &ge;3 diarrhoea 28.6% with sulfasalazine vs 11% with placebo (P = .04), so treatment was halted. Final: grade 2 diarrhoea 19% vs 31%; grade &ge;3 26% (11/42) vs 10% (4/42), counts taken from the paper's table; overall distribution P = .41; ordinal OR 1.35, P = .46.",
        "Abdominal pain after RT more frequent with sulfasalazine (P = .02); antidiarrhoeal use 49% vs 29% (P = .06); stopping because of bowel toxicity or refusal 40% vs 13% (P = .02).",
        "Conclusion: sulfasalazine does not reduce enteritis during pelvic RT and may cause more adverse events; the authors advised against prophylactic use and said guideline recommendations should be reconsidered.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4955745")])

    sucralfate = E("NCCTG sucralfate trial (Martenson 2000, USA)", "oral sucralfate vs placebo to prevent diarrhoea during pelvic RT", [
        "Randomised, double-blind, placebo-controlled phase III; sucralfate 2 g four times daily vs placebo; 123 evaluable (62 sucralfate, 61 placebo), balanced for diagnosis, performance status, RT dose and tumour status.",
        "Martenson JA, et al. J Clin Oncol 2000;18(6):1239-1245. "
        + PL("Sucralfate in the prevention of treatment-induced diarrhea in patients receiving pelvic radiation therapy: a North Central Cancer Treatment Group phase III double-blind placebo-controlled trial", "Martenson", 2000)
        + " Author list beyond the first author not read.",
        "Faecal incontinence needing protective clothing 34% with sucralfate vs 16% with placebo (p = 0.04). Physician-reported nausea numerically worse with sucralfate (p = 0.3, not significant). Sucralfate did not reduce bowel toxicity on any endpoint.",
        "Conclusion: sucralfate did not reduce radiation bowel toxicity and appeared to worsen some GI symptoms. The Haddock 2007 report below comes from this trial.",
    ], read=[("evidence summary (Oncology Nursing Society)", "https://congress.ons.org/node/135011")], tags=["Secondary report only"])

    delia = E("Delia 2007 (Italy)", "VSL#3 probiotic vs placebo to prevent radiation diarrhoea", [
        "Randomised, double-blind, placebo-controlled; N=490 (245 per arm), 482 analysed (243 VSL#3, 239 placebo); post-operative RT 60-70 Gy for sigmoid, rectal or cervical cancer, as reported; one sachet of VSL#3 three times daily from the first day of RT (8 strains: 4 lactobacilli, 3 bifidobacteria, Streptococcus thermophilus).",
        "Delia P, Sansotta G, Donato V, et al. World J Gastroenterol 2007;13(6):912-915. "
        + PL("Use of probiotics for prevention of radiation-induced diarrhea", "Delia", 2007, doi="10.3748/wjg.v13.i6.912") + ".",
        "VSL#3 vs placebo: diarrhoea 31.6% (77/243) vs 51.8% (124/239), P &lt; 0.001; daily bowel movements 5.1 (SD 3) vs 14.7 (SD 6), P &lt; 0.05; time to loperamide 122 (SD 8) vs 86 (SD 6) hours, P &lt; 0.001. No bacteraemia or sepsis from the probiotic. The paper's grade 3-4 diarrhoea figures are internally inconsistent and are not given here.",
        "Conclusion: VSL#3 was easy, safe and feasible protection against radiation diarrhoea.",
    ], read=[("full text (WJG)", "https://www.wjgnet.com/1007-9327/full/v13/i6/912.htm")])

    liu = E("Liu 2017 meta-analysis (China)", "probiotics to prevent radiation diarrhoea", [
        "6 randomised trials, 917 participants (490 probiotic, 427 placebo).",
        "Liu MM, Li ST, Shu Y, et al. PLoS One 2017;12(6):e0178870. "
        + PL("Probiotics for prevention of radiation-induced diarrhea: a meta-analysis of randomized controlled trials", "Liu", 2017, pmid=28575095, doi="10.1371/journal.pone.0178870") + ".",
        "Radiation diarrhoea RR 0.55 (0.34-0.88), P = 0.01 (I2 87%); antidiarrhoeal use RR 0.68 (0.40-1.14), P = 0.14; Bristol stool scale RR 0.64 (0.35-1.17), P = 0.14.",
        "Conclusion: probiotics may help, but the evidence is limited by differences in strains, doses and grading; more trials are needed.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5456391/")], tags=["Meta-analysis"])

    mascc = G("after:Acute_GI_toxicity", "MASCC/ISOO: GI mucositis statements relevant to pelvic RT (2014, updated 2019-2020)", [
        ("Amifostine:", "intravenous amifostine &ge;340 mg/m2 to prevent radiation proctitis in patients receiving RT.", "Recommendation for (II)"),
        ("Sulfasalazine:", "systemic sulfasalazine 500 mg orally twice daily to prevent radiation enteropathy during pelvic RT. This 2014 suggestion predates the phase III Alliance N08C9 trial, which found no benefit and more harm."
         + refs(GR("Miller 2016 (N08C9)", "N08C9 (Alliance): a phase 3 randomized study of sulfasalazine versus placebo in the prevention of acute diarrhea in patients receiving pelvic radiation therapy", "Miller", 2016, pmid=27354129, doi="10.1016/j.ijrobp.2016.01.063")),
         "Suggestion for (II)"),
        ("5-ASA compounds:", "mesalazine and olsalazine should not be used to prevent acute radiation diarrhoea during pelvic RT.", "Recommendation against (I)"),
        ("Oral sucralfate:", "should not be used to treat GI mucositis during RT for solid tumours."
         + refs(GR("Martenson 2000", "Sucralfate in the prevention of treatment-induced diarrhea in patients receiving pelvic radiation therapy: a North Central Cancer Treatment Group phase III double-blind placebo-controlled trial", "Martenson", 2000)),
         "Recommendation against (I)"),
        ("Misoprostol suppositories:", "should not be used to prevent acute radiation proctitis during prostate RT.", "Recommendation against (I)"),
        ("Probiotics:", "probiotics containing Lactobacillus may help prevent diarrhoea from chemotherapy and/or RT for pelvic cancer (2014; unchanged in 2020)."
         + refs(GR("Delia 2007", "Use of probiotics for prevention of radiation-induced diarrhea", "Delia", 2007, doi="10.3748/wjg.v13.i6.912"),
                GR("Liu 2017", "Probiotics for prevention of radiation-induced diarrhea: a meta-analysis of randomized controlled trials", "Liu", 2017, pmid=28575095, doi="10.1371/journal.pone.0178870")),
         "Suggestion for (III)"),
        ("Sucralfate enemas:", "to treat chronic radiation proctitis with rectal bleeding.", "Suggestion for (III)"),
        ("Hyperbaric oxygen:", "to treat radiation proctitis after RT for solid tumours; the level of evidence was raised from IV (2014) to II in the 2020 summary. Trial data are on the " + wiki("Toxicity/Rectum", "rectum toxicity page") + ".",
         "Suggestion for (II; IV in 2014)"),
        ("2019 update:", "the 2019 review (78 papers, 13 interventions, 25 included) could make no new guideline for any agent because the evidence was inadequate or conflicting; the 2020 summary lists the other 2014 statements as unchanged. The 2014 octreotide statement concerns chemotherapy diarrhoea in stem-cell transplant, not RT.", ""),
    ], "Lalla RV, Bowen J, Barasch A, et al. MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy. Cancer 2014;120(10):1453-1461. "
       + PL("MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy", "Lalla", 2014, pmid=24615748, doi="10.1002/cncr.28592")
       + ". Read at " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4164022", "PMC") + ". "
       + "Bowen JM, Gibson RJ, Coller JK, et al. Support Care Cancer 2019;27:4011-4022. "
       + PL("Systematic review of agents for the management of cancer treatment-related gastrointestinal mucositis and clinical practice guidelines", "Bowen", 2019, doi="10.1007/s00520-019-04892-0")
       + " (abstract and conclusions only, " + a("https://link.springer.com/content/pdf/10.1007/s00520-019-04892-0.pdf", "Springer") + "). "
       + "Elad S, Cheng KKF, Lalla RV, et al. Cancer 2020;126(19):4423-4431. "
       + PL("MASCC/ISOO clinical practice guidelines for the management of mucositis secondary to cancer therapy", "Elad", 2020, pmid=32786044, doi="10.1002/cncr.33100")
       + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7540329", "PMC") + "; its supporting table with the wording of the unchanged statements was not read). Levels of evidence I-V as printed.")

    quantec_box = S("after:Acute_GI_toxicity", "Dose-volume tolerance: QUANTEC", [quantec])
    tech_box = S("after:Acute_GI_toxicity", "IMRT vs 3D-CRT or 4-field pelvic RT: randomised trials and meta-analysis", [timec, parcer, lin])
    prev_box = S("after:Acute_GI_toxicity", "Preventing acute GI toxicity: Cochrane review and randomised trials",
                 [cochrane, n00ca, rtog0315, n08c9, sucralfate, delia, liu],
                 intro="Drug trials below are placebo-controlled; the probiotic data are heterogeneous.")
    # Same-place boxes show in reverse order of this list.
    return (SB,
            "Small bowel toxicity: QUANTEC small bowel; IMRT vs 3D-CRT/4-field trials (NRG/RTOG 1203 TIME-C, PARCER, Lin 2018 meta-analysis); prevention of acute GI toxicity (Cochrane 2018, octreotide N00CA and RTOG 0315, sulfasalazine N08C9, sucralfate, probiotics); MASCC/ISOO guideline statements",
            [top, mascc, prev_box, tech_box, quantec_box])


# ---------------------------------------------------------------- Toxicity/Rectum
def rectum():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Rectal spacers:</b> in the SpaceOAR pivotal trial, 3-year grade &ge;2 late rectal toxicity was 5.7% without vs 0% with a hydrogel spacer, and bowel quality-of-life declines were less common. A hyaluronic acid spacer cut acute grade &ge;2 GI toxicity with 60 Gy in 20 fractions (2.9% vs 13.8%). A 2020 meta-analysis (mostly non-randomised, manufacturer-funded) found late grade &ge;2 rectal toxicity 1.5% vs 5.7% (RR 0.23).</li>
<li><b>Technique and fractionation:</b> in a Brazilian randomised trial of 70 Gy in 25 fractions, IMRT lowered late grade &ge;2 GI toxicity from 21.7% to 6.4%. In PACE-B, cumulative 2-year grade &ge;2 GI toxicity was similar after 5-fraction SBRT and longer schedules (7.8% vs 8.1%). PARTIQoL (congress report) found no difference in bowel function at 2 years between protons and IMRT.</li>
<li><b>Dose-volume:</b> QUANTEC rectal limits (V50 under 50%, V60 under 35%, V65 under 25%, V70 under 20%, V75 under 15%) are predicted to keep grade &ge;2 late rectal toxicity under 15% for doses up to 79.2 Gy.</li>
<li><b>Treating chronic radiation proctopathy:</b> hyperbaric oxygen trials disagree: Clarke 2008 found more responders (88.9% vs 62.5%), but the sham-controlled HOT2 found no benefit. ORBIT found that algorithm-based gastroenterological care improved bowel symptoms more than a self-help booklet. The BSG 2025 guidance covers investigation and treatment.</li>
</ul>""")

    quantec = E("QUANTEC (Michalski 2010, USA)", "dose-volume effects and radiation-induced rectal injury", [
        "Pooled review and NTCP modelling of published data, conventional fractionation up to about 78-79 Gy.",
        "Michalski JM, Gay H, Jackson A, et al. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S123-S129. "
        + PL("Radiation dose-volume effects in radiation-induced rectal injury", "Michalski", 2010, pmid=20171506, doi="10.1016/j.ijrobp.2009.03.078") + ".",
        "The volume of rectum receiving &ge;60 Gy was consistently linked to the risk of grade &ge;2 rectal toxicity; Lyman-Kutcher-Burman parameters from four clinical series were remarkably consistent. Pooled best estimates (95% CI): n = 0.09 (0.04-0.14); m = 0.13 (0.10-0.17); TD50 = 76.9 Gy (73.7-80.1); without the MD Anderson data TD50 78.5 Gy (75.2-81.8).",
        "Limits: V50 under 50%, V60 under 35%, V65 under 25%, V70 under 20%, V75 under 15%, offered as a conservative starting point for 3D planning and not validated as safe. The models predict these limit grade &ge;2 late rectal toxicity to under 15% and grade &ge;3 to under 10% for prescriptions up to 79.2 Gy in 1.8-2 Gy fractions. Cutting V75 from 15% to 10% has a significant effect on predicted NTCP; cutting V50 from 50% to 45% has relatively little.",
        "Rectum outlined from above the anal verge to the turn into the sigmoid colon, including its contents. For hypofractionation, convert DVH bins to 1.8-2 Gy equivalents with alpha/beta 3 Gy (5.4 Gy proposed by some; 3 Gy is conservative). An interim robotic SBRT report (36.25 Gy in 5 fractions) is cited with fewer severe rectal toxicities when treatment was given every other day rather than on consecutive days.",
        "Conclusion: V60 is key; the models may need changes for IMRT and protons.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/pmid/20171506")], tags=["Pooled review"])

    viani = E("Viani 2016 (Brazil)", "IMRT vs 3D-CRT, both 70 Gy in 25 fractions, for localised prostate cancer", [
        "Randomised trial; N=215: IMRT (109) vs 3D-CRT (106); 70 Gy in 25 fractions (2.8 Gy per fraction); modified RTOG toxicity criteria; Phoenix definition of biochemical failure. Single institution.",
        "Viani GA, et al. Cancer 2016;122(13):2004-2011. "
        + PL("Intensity-modulated radiotherapy reduces toxicity with similar biochemical control compared with 3-dimensional conformal radiotherapy for prostate cancer: a randomized clinical trial", "Viani", 2016, pmid=27028170)
        + " Author list not read.",
        "3D-CRT vs IMRT: acute grade &ge;2 GI 24% vs 7% (P = .001); acute grade &ge;2 GU 27% vs 9% (P = .001); late grade &ge;2 GI (highest rate over follow-up) 21.7% vs 6.4% (P = .001); late grade &ge;2 GU 12.3% vs 3.7% (P = .02).",
        "5-year freedom from biochemical failure IMRT 95.4% vs 3D-CRT 94.3% (P = .678); see " + wiki("Prostate/IMRT", "prostate IMRT") + ".",
        "Conclusion: IMRT lowered bladder and rectal dose, giving fewer grade &ge;2 GI and GU toxicities without loss of biochemical control.",
    ], read=[("abstract (BVS/LILACS)", "https://pesquisa.bvsalud.org/bvsiec/resource/pt/mdl-27028170")], tags=["Read in abstract only"])

    partiqol = E("PARTIQoL (USA, 29 centres; NCT01617161)", "proton therapy vs IMRT for low- or intermediate-risk prostate cancer", [
        "Randomised phase III; N=450, no ADT, June 2012-November 2021; conventional or moderately hypofractionated RT. Primary endpoint: patient-reported bowel function at 24 months.",
        "Efstathiou JA, Yeap BY, Michalski JM, et al. ASTRO 2024 Annual Meeting, abstract LBA01 (30 September 2024). No journal publication was found.",
        "Median follow-up 60.3 months.",
        "Mean bowel score (out of 100) 93.7 vs 93.5 at baseline and 91.8 vs 91.9 at 2 years, about a 2% decline in each arm, p = 0.836. No differences in any quality-of-life domain at any time point. The ASTRO release gives the first figure of each pair to IMRT; the ASCO Post report gives the scores to the opposite arms. Either way the difference is negligible. Rectal bleeding and grade &ge;2 GI rates were not read.",
        "5-year progression-free survival 93.7% vs 93.4%, p = 0.706; see " + wiki("Prostate/Protons", "prostate protons") + ".",
        "Conclusion: both modalities gave equally excellent quality of life and tumour control.",
    ], read=[("ASTRO press release", "https://www.astro.org/news-and-publications/news-and-media-center/news-releases/2024/astro24efstathiou"),
             ("news report (ASCO Post)", "https://ascopost.com/articles/2025/04-april/proton-therapy-and-intensity-modulated-radiation-therapy-for-localized-prostate-cancer/")],
       tags=["Congress report only"])

    paceb = E("PACE-B (Tree 2022, UK/Ireland/Canada)", "5-fraction SBRT vs conventional or moderately hypofractionated RT for prostate cancer: 2-year GI toxicity", [
        "Open-label randomised phase III non-inferiority trial; N=874 low- or intermediate-risk, no ADT, August 2012-January 2018; control 78 Gy in 39 fractions or (from March 2016) 62 Gy in 20 fractions (441) vs SBRT 36.25 Gy in 5 fractions over 1-2 weeks (433).",
        "Tree AC, Ostler P, van der Voet H, et al. Lancet Oncol 2022. "
        + PL("Intensity-modulated radiotherapy versus stereotactic body radiotherapy for prostate cancer (PACE-B): 2-year toxicity results from an open-label, randomised, phase 3, non-inferiority trial", "Tree", 2022)
        + " Volume, pages and DOI not verified.",
        "Control vs SBRT: cumulative RTOG grade &ge;2 GI toxicity at 2 years 8.1% (95% CI 5.8-11.1) vs 7.8% (5.6-10.9), HR 0.98 (0.60-1.58), p = 0.92. Cumulative RTOG grade &ge;2 GU toxicity 10.6% (8.0-14.0) vs 18.3% (14.9-22.4), HR 1.80 (1.25-2.61), p = 0.0015.",
        "Point prevalence at 24 months: RTOG grade &ge;2 GI 2.9% (11/382) vs 1.6% (6/384), p = 0.32; GU 2.1% vs 3.4%, p = 0.39. No grade &ge;4 toxicity or treatment-related deaths.",
        "Conclusion: 2-year toxicity was similar and prostate SBRT was safe; cumulative GI toxicity did not differ while cumulative GU toxicity was higher with SBRT. Disease control is covered on " + wiki("Prostate/Hypofractionation", "prostate hypofractionation") + ".",
    ], read=[("accepted manuscript (Cardiff ORCA)", "https://orca.cardiff.ac.uk/157783/1/STAFFURTH%2C%20JOHN%20-%20PACE%20B%20late%20toxicity%20manuscript%20v4.0%20Accepted.pdf"),
             ("news report (ASCO Post)", "https://ascopost.com/articles/2022/09-september/2-year-toxicity-with-conventional-imrt-vs-hypofractionated-sbrt-for-localized-prostate-cancer/")])

    smeenk = E("Smeenk 2010 systematic review (Netherlands/USA)", "endorectal balloons in prostate RT", [
        "Systematic review without pooling; mostly planning and non-randomised studies.",
        "Smeenk RJ, Teh BS, Butler EB, et al. Radiother Oncol 2010;95(3):277-282. "
        + PL("Is there a role for endorectal balloons in prostate radiotherapy? A systematic review", "Smeenk", 2010) + ".",
        "Balloons were generally well tolerated, with a higher risk of balloon-related problems in men with existing anorectal disease. Planning studies show lower rectal and anal wall doses. Clinical data are scarce: only one study showed less late rectal damage. There was no consensus on prostate immobilisation; extra set-up and correction protocols were advised.",
        "Conclusion: clinical trials are needed to confirm less anorectal toxicity, and the immobilising effect needs study with advanced position verification. No phase III balloon trial was found; the only randomised data are the small Nijmegen trial (48 patients) above.",
    ], read=[("abstract (Houston Methodist Scholars)", "https://scholars.houstonmethodist.org/en/publications/is-there-a-role-for-endorectal-balloons-in-prostate-radiotherapy-/")],
       tags=["Systematic review", "Read in abstract only"])

    spaceoar = E("SpaceOAR pivotal trial (Mariados 2015, USA; NCT01538628)", "PEG hydrogel rectal spacer vs no spacer with image-guided IMRT for prostate cancer", [
        "Randomised 2:1, single-blind, 20 centres; N=222 men with clinical T1-T2 prostate cancer: spacer (149) vs control (73); 79.2 Gy in 1.8 Gy fractions.",
        "Mariados N, Sylvester J, Shah D, et al. Int J Radiat Oncol Biol Phys 2015;92(5):971-977. "
        + PL("Hydrogel spacer prospective multicenter randomized controlled pivotal trial: dosimetric and clinical effects of perirectal spacer application in men undergoing prostate image guided intensity modulated radiation therapy", "Mariados", 2015, doi="10.1016/j.ijrobp.2015.04.030") + ".",
        "Median follow-up 15 months.",
        "Spacer placed successfully in 99%, rated easy or very easy in 98.7%. Perirectal space about 12.6 mm vs 1.6 mm. Mean rectal V70 12.4% fell to 3.3% with the spacer. Less acute rectal pain with the spacer. Late rectal toxicity 2.0% (spacer) vs 7.0% (control), with no late toxicity above grade 1 in the spacer arm. No device-related serious adverse events. Fewer spacer patients had a 10-point decline in bowel quality of life at 15 months. MRI at 12 months confirmed absorption.",
        "Conclusion: the spacer was well tolerated, and the larger perirectal space reduced rectal dose and the severity of rectal toxicity.",
        ("Final 3-year results (Hamstra 2017): 63% evaluable at 3 years (46 control, 94 spacer).", [
            "Hamstra DA, Mariados N, Sylvester J, et al. Int J Radiat Oncol Biol Phys 2017;97(5):976-985. "
            + PL("Continued benefit to rectal separation for prostate radiation therapy: final results of a phase III trial", "Hamstra", 2017, doi="10.1016/j.ijrobp.2016.12.024")
            + ". Median follow-up 37 months. Full text read at " + a("https://core.ac.uk/download/84911351.pdf", "CORE (PDF)") + ".",
            "Control vs spacer: rectal V70 10% vs 2% (79% relative reduction). 3-year late rectal toxicity grade &ge;1 9.2% vs 2.0% (P = .028); grade &ge;2 5.7% vs 0% (P = .012); one grade 3 rectal toxicity, in the control arm.",
            "Bowel quality-of-life decline at 3 years: &ge;5 points (minimal important difference) 41% vs 14% (P = .002); &ge;10 points 21% vs 5% (P = .02). Mean difference at 3 years 5.8 points favouring the spacer, favouring it from 6 months onward (P = .002). Urinary decline &ge;6 points 30% vs 17% (P = .04) and &ge;12 points 23% vs 8% (P = .02); mean urinary difference 3.9 points, below the minimal important difference.",
            "Conclusion: the benefits in rectal dose, toxicity and quality of life were kept or grew with longer follow-up. 37% of patients could not be evaluated at 3 years.",
        ]),
    ], read=[("abstract (Penn State)", "https://pure.psu.edu/en/publications/hydrogel-spacer-prospective-multicenter-randomized-controlled-piv/")],
       tags=["Read in abstract only"])

    ha = E("Hyaluronic acid spacer trial (Mariados 2023, USA/Australia/Spain; NCT04189913)", "hyaluronic acid rectal spacer vs no spacer with hypofractionated prostate RT", [
        "Randomised pivotal device trial; 260 consented, 201 randomised 2:1 to spacer or no spacer; 60 Gy in 20 fractions to the PTV.",
        "Mariados NF, et al. JAMA Oncol 2023;9(4):511-518. "
        + PL("Hyaluronic acid spacer for hypofractionated prostate radiation therapy: a randomized clinical trial", "Mariados", 2023, pmid=36757690)
        + ". Full author list and DOI not read.",
        "Follow-up 6 months (acute endpoints).",
        "Primary endpoint: 131/133 (98.5%; 95% CI 94.7-99.8) in the spacer arm achieved a reduction of &ge;25% in rectal V54; mean reduction 85.0% (SD 20.9%); P &lt; .001 against a 70% performance threshold.",
        "Acute (up to 3 months) grade &ge;2 GI toxicity: 4/136 (2.9%) with spacer vs 9/65 (13.8%) without; difference -10.9%, P = .01. Late toxicity not yet reported. Denominators differ between endpoints.",
        "Conclusion: the spacer improved rectal dosimetry and reduced acute grade &ge;2 GI toxicity, and should potentially be considered with hypofractionated RT.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-36757690"),
             ("news report (ASCO Post)", "https://ascopost.com/articles/2023/02-february/hyaluronic-acid-rectal-spacer-in-hypofractionated-radiation-therapy-for-prostate-cancer/")],
       tags=["Read in abstract only", "Early results only"])

    miller = E("Miller 2020 meta-analysis (USA)", "perirectal hydrogel spacer vs none in prostate RT", [
        "7 studies (1 randomised trial, 6 cohort studies), 1,011 men (486 spacer, 525 control); median follow-up 26 months (range 3-63).",
        "Miller LE, Efstathiou JA, Bhattacharyya SK, et al. JAMA Netw Open 2020;3(6):e208221. "
        + PL("Association of the placement of a perirectal hydrogel spacer with the clinical outcomes of men receiving radiotherapy for prostate cancer: a systematic review and meta-analysis", "Miller", 2020, pmid=32585020, doi="10.1001/jamanetworkopen.2020.8221") + ".",
        "Spacer vs control: rectal V70 3.5% vs 10.4%, mean difference -6.5% (95% CI -10.5 to -2.5), P = .001 (6 studies; I2 = 97%). Early (up to 3 months) grade &ge;2 rectal toxicity 4.5% vs 4.1%, RR 0.82 (0.52-1.28), P = .38. Late (after 3 months) grade &ge;2 rectal toxicity 1.5% vs 5.7%, RR 0.23 (0.06-0.99), P = .05 (4 studies).",
        "EPIC bowel quality of life: early mean difference 0.2 (-3.1 to 3.4), P = .92; late 5.4 (2.8-8.0), P &lt; .001 (2 studies), above the 4-point minimal clinically important difference. Placement successful in 97.0%; procedural complications 0-10% across studies, mild and transient, and reported inconsistently.",
        "Conclusion: the spacer was associated with lower rectal dose, fewer late rectal toxic effects and better late bowel quality of life. Mostly non-randomised data; funded by the manufacturer (Boston Scientific).",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7301230")],
       tags=["Meta-analysis", "Mixed randomised and observational studies"])

    hot2 = E("HOT2 (Glover 2016, UK)", "hyperbaric oxygen vs sham for chronic bowel symptoms after pelvic RT", [
        "Randomised, double-blind, sham-controlled phase III; 10 UK hyperbaric centres, August 2009-October 2012; N=84 randomised 2:1 (HBO 55, sham 29); bowel symptoms 12 months or more after pelvic RT despite at least 3 months of optimal medical therapy. HBO 100% oxygen at 2.4 ATA for 90 minutes daily, 5 days a week for 8 weeks (40 sessions); sham air at 1.3 ATA on the same schedule.",
        "Glover M, Smerdon GR, Andreyev HJ, et al. Lancet Oncol 2016;17(2):224-233. "
        + PL("Hyperbaric oxygen for patients with chronic bowel dysfunction after pelvic radiotherapy (HOT2): a randomised, double-blind, sham-controlled phase 3 trial", "Glover", 2016, pmid=26703894, doi="10.1016/S1470-2045(15)00461-1") + ".",
        "Median follow-up 13.2 months (IQR 12.4-14.2); outcomes at 12 months.",
        "HBO vs sham, median change from baseline: IBDQ bowel function 3.5 (IQR -3 to 11) vs 4 (-6 to 9), p = 0.50 (the abstract gives 4 for HBO, the table 3.5); IBDQ rectal bleeding 3 (1 to 3) vs 1 (1 to 2), p = 0.092. LENT SOMA rectum -1 vs -1.5 (p = 0.12); LENT SOMA intestine 0 vs 0 (p = 0.20). No significant differences in CTCAE or quality of life.",
        "Exploratory: improvement of 1 point or more in rectal bleeding 74% (26/35) vs 67% (10/15), difference 7.6% (95% CI -20.3 to 35.5), p = 0.58. A sensitivity analysis for rectal bleeding gave p = 0.040; per-protocol analysis not significant.",
        "Adverse events: refractive change (myopia) 30% (16/53) vs 11% (3/28); ear pain or barotrauma 28% vs 21%; 8 serious adverse events, none related to treatment.",
        "Conclusion: no evidence that patients with chronic radiation GI symptoms, including rectal bleeding, benefit from HBO; more level 1 evidence is urgently needed.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4737893")])

    clarke = E("Clarke 2008 (USA/international)", "hyperbaric oxygen vs sham for refractory radiation proctitis", [
        "Randomised, double-blind, sham-controlled crossover trial; 226 assessed, 150 entered, 120 evaluable; HBO at 2.0 ATA vs air at 1.1 ATA, with the sham group later crossed over to HBO. Blinded re-evaluation at 3 and 6 months and yearly to 5 years. Number of sessions not read.",
        "Clarke RE, Tenorio LMC, Hussey JR, et al. Int J Radiat Oncol Biol Phys 2008;72(1):134-143. "
        + PL("Hyperbaric oxygen treatment of chronic refractory radiation proctitis: a randomized and controlled double-blind crossover trial with long-term follow-up", "Clarke", 2008, pmid=18342453, doi="10.1016/j.ijrobp.2007.12.048") + ".",
        "After initial allocation: SOMA-LENT scores improved in both groups, about twice as much with HBO (5.00 vs 2.61, p = 0.0019); mean score lower with HBO (p = 0.0150). Clinical responders 88.9% vs 62.5% (p = 0.0009; intention to treat p = 0.0006); absolute risk reduction 32%, number needed to treat 3. Bowel-bother quality of life better with HBO, a difference that disappeared after crossover.",
        "Conclusion: HBO significantly improved healing of refractory radiation proctitis, reducing other medical treatment and largely avoiding advanced interventions. The result contrasts with the negative HOT2 trial.",
    ], read=[("abstract (PubMed mirror, CureHunter)", "https://www.curehunter.com/public/pubmed18342453.do"),
             ("abstract summary (OSTI)", "https://www.osti.gov/biblio/21124434")],
       tags=["Read in abstract only"])

    cochrane = E("Cochrane review (van de Wetering 2016, Netherlands/Belgium/UK)", "non-surgical interventions for late rectal problems (proctopathy) after pelvic RT", [
        "16 randomised or quasi-randomised trials, 993 participants; trials too different to pool.",
        "van de Wetering FT, Verleye L, Andreyev HJN, et al. Cochrane Database Syst Rev 2016;(4):CD003455. "
        + PL("Non-surgical interventions for late rectal problems (proctopathy) of radiotherapy in people who have received radiotherapy to the pelvis", "van de Wetering", 2016, pmid=27111831, doi="10.1002/14651858.CD003455.pub2") + ".",
        "Single trials (GRADE certainty): HBO 2.0 ATA vs sham (Clarke 2008, n=150): healed or improved RR 1.42 (1.14-1.77) [moderate]. Argon plasma coagulation (APC) with oral sucralfate vs APC with placebo (n=122): endoscopic score 6-9 at week 8 favoured APC with placebo, RR 2.26 (1.12-4.55); no difference at week 16, RR 1.32 (0.56-3.10) [low-moderate]. Formalin 4% vs sucralfate-steroid enema (n=102): symptom and sigmoidoscopic scores favoured formalin (P = 0.001) [very low-low].",
        "Colonic irrigation with ciprofloxacin and metronidazole vs formalin 4% (n=50): bleeding, urgency and diarrhoea favoured irrigation (P = 0.007, 0.0004, 0.007); satisfaction RR 1.92 (1.16-3.16) [low]. Topical formalin vs APC (n=30): no significant difference; bleeding control 100% vs 94% [low]. APC vs bipolar electrocoagulation (n=30): telangiectasia eradication RR 0.86 (0.64-1.14) [low]; bipolar vs heater probe not significant.",
        "Oral sulfasalazine with rectal prednisolone vs rectal sucralfate: clinical improvement RR 0.57 (0.35-0.92), favouring sucralfate [low]. Metronidazole added to mesalazine and betamethasone (60 enrolled): bleeding reduction RR 1.57 (0.96-2.57), significant at 4 weeks, 3 months and 12 months [very low]. Hydrocortisone mousse vs betamethasone enema (n=32): endoscopic improvement RR 2.10 (0.98-4.48); poor tolerance RR 0.17 (0.05-0.67), favouring hydrocortisone.",
        "Pentoxifylline (n=40): bleeding cessation RR 1.33 (0.88-2.03), not significant. Short-chain fatty acid enemas (2 small trials): not significant. Retinol palmitate (n=19): response RR 3.11 (0.89-10.86), not significant; change in symptom score favoured retinol (P = 0.013). Nurse- or gastroenterologist-led algorithm vs booklet (ORBIT, n=218): see below [low].",
        "Conclusion: rectal sucralfate, metronidazole added to anti-inflammatory treatment, and HBO look promising, but the evidence comes from single small studies; large multicentre placebo-controlled trials with patient-relevant outcomes are needed. Whether HOT2 (published February 2016) was included was not checked.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7173735")], tags=["Systematic review"])

    orbit = E("ORBIT (Andreyev 2013, UK)", "algorithm-based gastroenterological care vs usual care for chronic GI symptoms after pelvic RT", [
        "Randomised, 3 arms; N=218 with GI symptoms persisting 6 months after pelvic RT, November 2007-December 2011; randomised 1:1:1 (stratified by tumour site and baseline bowel dysfunction) to nurse-led algorithm care (80), gastroenterologist-led algorithm care (70) or usual care with a self-help booklet (68). Primary endpoint: change in IBDQ bowel subset (IBDQ-B) score at 6 months, intention to treat.",
        "Andreyev HJN, Benton BE, Lalji A, et al. Lancet 2013 (online 21 December 2013). "
        + PL("Algorithm-based management of patients with gastrointestinal symptoms in patients after pelvic radiation treatment (ORBIT): a randomised controlled trial", "Andreyev", 2013)
        + " Volume and pages not verified.",
        "IBDQ-B change vs booklet: nurse-led mean difference 4.12 (95% CI 0.04-8.19; p = 0.04); gastroenterologist-led 5.47 (1.14-9.81; p = 0.01). Nurse vs gastroenterologist: mean difference 1.36 (one-sided 95% CI lower bound -1.48), used to test non-inferiority.",
        "Conclusion: targeted algorithm-based care improved radiation-induced GI symptoms more than usual care, and for most patients a trained nurse can deliver it.",
    ], read=[("abstract (QxMD)", "https://read.qxmd.com/read/24067488/algorithm-based-management-of-patients-with-gastrointestinal-symptoms-in-patients-after-pelvic-radiation-treatment-orbit-a-randomised-controlled-trial")],
       tags=["Read in abstract only"])

    bsg = G("after:Management", "BSG 2025: GI symptoms and complications of cancer treatment (pelvic RT statements)", [
        ("Prevention during pelvic RT (Recs 29-31):", "dietary counselling and/or protein supplements may reduce toxicity; probiotics with Lactobacilli, with or without bifidobacteria, may reduce acute RT diarrhoea; a high-fibre diet may reduce toxicity. Dietary measures are burdensome and should not be used outside clinical trials. Glutamine does not prevent RT diarrhoea; most other drugs only in trials."
         + refs(GR("Lawrie 2018 (Cochrane)", "Interventions to reduce acute and late adverse gastrointestinal effects of pelvic radiotherapy for primary pelvic cancers", "Lawrie", 2018, pmid=29360138, doi="10.1002/14651858.CD012529.pub2")), ""),
        ("Chronic diarrhoea after pelvic (chemo)RT:", "often due to lactose intolerance, bile acid diarrhoea and/or small intestinal bacterial overgrowth (SIBO); early diagnosis improves outcome. Bile acid diarrhoea: diagnose by SeHCAT; low-fat diet when mild; bile acid sequestrants when moderate or severe, colesevelam being more effective and better tolerated than colestyramine. SIBO: test rather than treat empirically; rifaximin 550 mg twice daily for 1-2 weeks works in about 60-80% of proven cases. Lactose intolerance: remove only lactose-containing products.", ""),
        ("Bleeding radiation proctopathy:", "investigate rather than assume telangiectasia; the bleeding is ischaemic; treat only if symptoms demand it (transfusion-dependent or recurrent anaemia, quality of life). Optimising bowel function and stopping anticoagulants or antiplatelets where possible often reduce bleeding. Sucralfate enemas are useful as temporary treatment. APC is widely used but has serious complications in up to 26%, and is absolutely contraindicated on the anterior rectal wall after prostate brachytherapy. Formalin lacks long-term and placebo-controlled data and can cause prolonged severe colitis. Biopsy is not needed when the appearance is typical.", ""),
        ("Hyperbaric oxygen:", "a meta-analysis and a Cochrane review suggest significant benefit, but randomised data are contradictory, and there is little benefit before about 30 sessions."
         + refs(GR("Clarke 2008", "Hyperbaric oxygen treatment of chronic refractory radiation proctitis: a randomized and controlled double-blind crossover trial with long-term follow-up", "Clarke", 2008, pmid=18342453, doi="10.1016/j.ijrobp.2007.12.048"),
                GR("HOT2 2016", "Hyperbaric oxygen for patients with chronic bowel dysfunction after pelvic radiotherapy (HOT2): a randomised, double-blind, sham-controlled phase 3 trial", "Glover", 2016, pmid=26703894, doi="10.1016/S1470-2045(15)00461-1"),
                GR("van de Wetering 2016 (Cochrane)", "Non-surgical interventions for late rectal problems (proctopathy) of radiotherapy in people who have received radiotherapy to the pelvis", "van de Wetering", 2016, pmid=27111831, doi="10.1002/14651858.CD003455.pub2")), ""),
    ], "Andreyev J, Adams R, Bornschein J, et al. British Society of Gastroenterology practice guidance on the management of acute and chronic gastrointestinal symptoms and complications as a result of treatment for cancer. Gut 2025;74:1040-1067. "
       + PL("British Society of Gastroenterology practice guidance on the management of acute and chronic gastrointestinal symptoms and complications as a result of treatment for cancer", "Andreyev", 2025, doi="10.1136/gutjnl-2024-333812")
       + ". Published online 10 March 2025; 26 authors, including 5 people with lived experience of cancer; 103 recommendations agreed by consensus (90% or more agreement) without evidence grades, largely based on observational data. It updates the 2012 BSG guidance. Full text read in the accepted manuscript at "
       + a("https://orca.cardiff.ac.uk/id/eprint/177173/1/1040.full.pdf", "Cardiff ORCA (PDF)") + "; statements quoted or closely paraphrased.")

    # Same-place boxes show in reverse order of this list.
    return (RE,
            "Rectum toxicity: PACE-B 2-year GI toxicity; Viani 2016 IMRT vs 3D-CRT and PARTIQoL protons vs IMRT; QUANTEC rectum; Smeenk 2010 balloon review; rectal spacer trials (SpaceOAR, hyaluronic acid) and Miller 2020 meta-analysis; HOT2, Clarke 2008, Cochrane 2016 and ORBIT for chronic proctopathy; BSG 2025 guidance",
            [top,
             S("after:RT_Tolerance_(Prostate_CA)", "5-fraction SBRT vs longer schedules: GI toxicity in PACE-B", [paceb]),
             S("after:3D-CRT_vs_IMRT", "Randomised trials: IMRT vs 3D-CRT, and protons vs IMRT", [viani, partiqol],
               intro="Pelvic IMRT trials in gynaecological cancer (NRG/RTOG 1203 TIME-C, PARCER) are on the " + wiki("Toxicity/Small_bowel", "small bowel toxicity page") + "."),
             S("after:DVH_Models", "QUANTEC rectal dose-volume limits: details", [quantec]),
             S("after:Rectal_Balloons", "Endorectal balloons: systematic review", [smeenk]),
             S("after:Perirectal_fat_injection", "Rectal spacers: randomised trials and meta-analysis", [spaceoar, ha, miller]),
             bsg,
             S("after:Management", "Treating chronic radiation proctopathy and bowel symptoms: randomised trials and Cochrane review", [hot2, clarke, cochrane, orbit])])


def pages():
    return [small_bowel(), rectum()]
