#!/usr/bin/env python3
"""NeoRO additions for the eye and vascular benign topics (December 2026 benign sweep).

Updates (existing wikibook pages): Eye/Graves, Benign/Vascular_Brachytherapy,
Benign/Vascular_Brachytherapy/Randomized.
New NeoRO pages: Pterygium, Orbital_pseudotumor (both already linked from the Benign index),
Benign/Macular_degeneration, Benign/Sialorrhoea, Benign/Hemangioma.

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes B3, plus the vertebral haemangioma parts of B1 and B2).
Run: cd scripts && python3 gen_benign_eye_vascular.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-22"


def after(heading, boxes):
    """Boxes placed after the same heading show in reverse order; list them in reading order here."""
    place = "after:" + heading
    return [b.replace('data-place="top"', f'data-place="{place}"', 1) for b in reversed(boxes)]


# ---------------------------------------------------------------- links
GRAVES = wiki("Eye/Graves", "Graves' orbitopathy")
BENIGN = wiki("Benign", "Benign diseases")
PTERYG = wiki("Pterygium", "Pterygium")
PSEUDO = wiki("Orbital_pseudotumor", "Orbital pseudotumour")
AMD = wiki("Benign/Macular_degeneration", "Macular degeneration")
HEMANG = wiki("Benign/Hemangioma", "Haemangioma")
SIAL = wiki("Benign/Sialorrhoea", "Sialorrhoea")
OCMEL = wiki("Eye/Ocular_melanoma", "Ocular melanoma")
SALIV = wiki("Head_%26_Neck/Salivary_gland", "Salivary gland tumours")
SPINE_SRS = wiki("Spinal_radiosurgery", "Spinal radiosurgery")
VBT = wiki("Benign/Vascular_Brachytherapy", "Vascular brachytherapy")
VBT_R = wiki("Benign/Vascular_Brachytherapy/Randomized", "Vascular brachytherapy: level I evidence")

EUPMC_GO = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10801172%20OR%20EXT_ID:14715820%20OR%20EXT_ID:11535445%20OR%20EXT_ID:10634372%20OR%20EXT_ID:8105213&format=json&resultType=core"


# ================================================================ 1. Graves' orbitopathy

EUGOGO = G("top", "EUGOGO 2021: medical management of Graves' orbitopathy (orbital radiotherapy)", [
    ("Place of orbital RT", "Orbital radiotherapy is an effective second-line treatment for moderate-to-severe and active Graves' orbitopathy, in combination with glucocorticoids, particularly when there is diplopia and/or restricted extraocular motility (recommendation 16).", "Strength 1, moderate quality (3 of 4)"),
    ("Second-line options", "Orbital RT combined with oral or intravenous glucocorticoids is one of six second-line options; the others include a second course of intravenous methylprednisolone, oral glucocorticoids with ciclosporin or azathioprine, teprotumumab, rituximab and tocilizumab (recommendation 24).", "Strength 1, moderate quality (3 of 4)"),
    ("RT with intravenous methylprednisolone", "The combination of orbital RT and intravenous methylprednisolone is suggested as a potential second-line treatment; this rests on expert opinion, with no randomised trial (recommendation 25).", "Strength 2, low quality (2 of 4)"),
    ("Not first line", "First-line treatment is intravenous methylprednisolone with mycophenolate; high-dose intravenous methylprednisolone alone in severe cases.", ""),
    ("Dose", "Usually 20 Gy per orbit in 10 daily fractions over 2 weeks; 1 Gy a week over 20 weeks is equally effective and better tolerated.", ""),
    ("Cautions", "Avoid in hypertensive or diabetic retinopathy and in patients under 35 years (remote risk of radiation-induced cancer). Transient worsening can be controlled with low-dose oral prednisone. In a 17-year follow-up of 1 Gy vs 2 Gy fractions, retinopathy appeared about 10 years after treatment in 5% of patients who had Graves' orbitopathy with diabetes and hypertension, and in none after the lower dose.", ""),
    ("Evidence summary in the guideline", "Several randomised trials found RT better than sham for diplopia and eye movements; two questioned its efficacy; one found RT equal to oral prednisone; trials show that RT adds to the effect of oral glucocorticoids. The guideline states that no randomised trial has tested RT with intravenous glucocorticoids (two retrospective series favour it). NeoRO note: the small Hong Kong trial of Ng et al. (2005), listed below under Randomized, added RT to an intravenous pulse followed by oral glucocorticoids.", ""),
], "From: Bartalena L, Kahaly GJ, Baldeschi L, Dayan CM, Eckstein A, Marcocci C, Marino M, Vaidya B, Wiersinga WM; EUGOGO. The 2021 European Group on Graves' orbitopathy (EUGOGO) clinical practice guidelines for the medical management of Graves' orbitopathy. Eur J Endocrinol 2021;185(4):G43-G67 ("
   + doi("10.1530/EJE-21-0479") + ", " + pm(34297684) + "). Read at: " + a("https://dial.uclouvain.be/pr/boreal/object/boreal:260993/datastream/PDF_01/view", "full text (UCLouvain repository)")
   + ". GRADE-style strength (1 strong, 2 weak) with quality of evidence shown as filled circles out of 4. Summarised in NeoRO's words; the reference list at the end of the PDF was not read.")

ATA = G("top", "ATA/ETA 2022 consensus statement: management of thyroid eye disease (radiotherapy)", [
    ("Key Point 7.2.1", "RT is a preferred treatment in patients with active moderate-to-severe thyroid eye disease whose principal feature is progressive diplopia.", "Preferred"),
    ("Key Point 7.2.2", "RT should be used cautiously in diabetic patients (retinopathy) and is relatively contraindicated under 35 years of age (theoretical lifetime tumour risk).", ""),
    ("Key Point 8.2.1", "RT may be considered to prevent dysthyroid optic neuropathy, or as an adjunct to its treatment.", "May be considered"),
    ("Table 8", "RT is a possible favoured choice when the disease does not respond to, or the patient cannot tolerate, glucocorticoids; diabetic and hypertensive retinopathy are listed as contraindications.", ""),
], "From: Burch HB, Perros P, Bednarczuk T, Cooper DS, Dolman PJ, Leung AM, Mombaerts I, Salvi M, Stan MN. Management of thyroid eye disease: a Consensus Statement by the American Thyroid Association and the European Thyroid Association. Eur Thyroid J 2022;11(6):e220189 ("
   + doi("10.1530/ETJ-22-0189") + ", " + pm(36479875) + "); also published in Thyroid 2022;32(12):1439-1470 (" + pm(36480280) + "). Read at: "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9727317", "full text (PMC)")
   + ". Not GRADE: \"preferred\" means at least two randomised trials with concordant efficacy; \"acceptable\" means discordant trials with a likely explanation, or a single positive trial; \"may be considered\" means unclear benefit. No dose or fractionation was given in the parts read.")

AAO_GO = G("top", "American Academy of Ophthalmology 2022: Ophthalmic Technology Assessment of orbital radiation", [
    ("Method", "Literature review (PubMed to February 2021): 55 articles screened, 18 included; the panel methodologist rated all 18 as level III.", ""),
    ("Findings", "Two large retrospective studies found RT, with or without corticosteroids, effective in preventing or treating compressive optic neuropathy; three found that RT helped corticosteroid tapering; several found that it may improve diplopia and soft-tissue signs.", "Level III"),
    ("Conclusion", "No level I or II evidence was found in its search, but the best available evidence supports orbital RT, with or without steroids, to prevent compressive optic neuropathy, improve restricted motility and reduce activity; it may help steroid tapering. Short-term risks are minor; long-term data are lacking.", ""),
    ("NeoRO note", "The sham-controlled randomised trials on this page (Mourits 2000, Prummel 2004, Gorman 2001) were apparently outside the assessment's inclusion criteria, so its \"no level I evidence\" statement should be read with that in mind.", ""),
], "From: Orbital Radiation for Thyroid Eye Disease: A Report by the American Academy of Ophthalmology. Ophthalmology 2022;129(4):450-455 ("
   + doi("10.1016/j.ophtha.2021.10.025") + ", " + pm(34895729) + "). Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/34895729/", "abstract (PubMed)") + ". Abstract only; authors not shown on the page read.")

GCGBD_GO = G("top", "German Cooperative Group on Benign Diseases (DEGRO) 2015 evidence summary: Graves' orbitopathy", [
    ("Evidence", "36 studies, 2,039 patients (29 retrospective, 5 randomised, 2 dose-optimisation studies). Good or excellent response in about 65-75%.", "Highest level of evidence 2b (dose-optimisation study)"),
    ("Recommendation", "RT \"shall be performed\".", "Grade B"),
    ("Dose", "Early inflammatory phase: 0.3-2.0 Gy per fraction to 2.4-16 Gy. Advanced inflammatory phase: 2.0 Gy per fraction to 16-20 Gy. Severe symptoms: 1 Gy weekly to 20 Gy.", ""),
], "From: Seegenschmiedt MH, Micke O, Muecke R; German Cooperative Group on Radiotherapy for Non-malignant Diseases (GCG-BD). Radiotherapy for non-malignant disorders: state of the art and update of the evidence-based practice guidelines. Br J Radiol 2015;88(1051):20150080 ("
   + doi("10.1259/bjr.20150080") + ", " + pm(25955230) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4628533", "full text (PMC)") + ".")

COCHRANE_GO = E("Cochrane review (Rajendram 2012)", "orbital radiotherapy for adult thyroid eye disease", [
    "Systematic review: 5 randomised trials, 244 participants; 2 compared RT with sham and 3 compared RT with, or added to, glucocorticoids.",
    "Rajendram R, Bunce C, Lee RW, Morley AM. Orbital radiotherapy for adult thyroid eye disease. Cochrane Database Syst Rev 2012;(7):CD007114. "
    + doi("10.1002/14651858.CD007114.pub2") + ", " + pm(22786503) + ".",
    "Primary composite success, two sham-controlled trials pooled: RR 1.92 (95% CI 1.27-2.91) in favour of RT. No pooled estimate for the glucocorticoid comparisons.",
    "Adverse events were local and mild (no figures in the abstract).",
    "Conclusion: RT is more effective than sham in mild to moderate thyroid eye disease; a single trial found no difference between RT and steroids alone; individual trials suggest RT with steroids is better than steroids alone; no difference in quality of life; long-term data are lacking. CIRTED (2018, below) post-dates this review.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22orbital%20radiotherapy%20for%20adult%20thyroid%20eye%20disease%22&format=json&resultType=core")],
   tags=["Cochrane systematic review", "Abstract only"])

CHEN_NMA = E("Chen 2020 network meta-analysis", "treatment strategies for active moderate-to-severe Graves' orbitopathy", [
    "Network meta-analysis of 33 randomised trials, 1,846 patients; search to July 2018.",
    "Chen G. Treatment strategies for Graves' ophthalmopathy: a network meta-analysis. Br J Ophthalmol 2020;104(4):551-556. "
    + doi("10.1136/bjophthalmol-2018-313697") + ", " + pm(31272958) + ". (The journal page names Chen G; an American Academy of Ophthalmology summary of apparently the same analysis names Zhou X, Zhou D, Wang J, et al.; authorship not resolved.)",
    "Compared with no treatment: orbital RT plus intravenous glucocorticoids OR 27.11 (95% CI 4.57-160.92), ranked first (mycophenolate second); orbital RT plus oral glucocorticoids OR 4.88 (1.25-19.06).",
    "Most of the evidence was of low or very low quality (GRADE); the author felt no robust recommendation was possible.",
], read=[("abstract (BJO)", "https://bjo.bmj.com/content/104/4/551.full"),
         ("AAO Editors' Choice summary", "https://www.aao.org/editors-choice/orbital-radiation-plus-iv-steroids-effective-grave")],
   tags=["Network meta-analysis", "Abstract only"])

XU_NMA = E("Xu 2018 network meta-analysis", "comparative efficacy of medical treatments for thyroid eye disease", [
    "Network meta-analysis of 23 randomised trials, 1,047 patients, 11 strategies plus placebo; 7 trials had an orbital RT arm (2 against sham).",
    "Xu N, Cui Y, Xie T, Zheng M. Comparative efficacy of medical treatments for thyroid eye disease: a network meta-analysis. J Ophthalmol 2018;2018:7184163. "
    + doi("10.1155/2018/7184163") + ", " + pm(30647961) + ".",
    "Response-rate ranking: intravenous glucocorticoids plus orbital RT first; orbital RT alone seventh of 12.",
    "Clinical activity score, orbital RT vs placebo: mean difference -0.35 (95% CI -0.92 to 0.22), not significant. Oral glucocorticoids plus RT vs oral glucocorticoids (ophthalmopathy index): 2.51 (1.40-3.63), significant. Intravenous glucocorticoids plus RT vs intravenous glucocorticoids (total eye score): -4.00 (-11.59 to 3.59), not significant.",
    "Conclusion: intravenous glucocorticoids with or without orbital RT, and teprotumumab, were favoured; orbital RT is a second-line option with modest benefit.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6311851/")], tags=["Network meta-analysis"])

CIRTED = E("CIRTED (UK multicentre; ISRCTN22471573)", "orbital RT vs sham RT, and azathioprine vs placebo, added to oral prednisolone", [
    "Randomised, double-blind, 2 x 2 factorial trial. 126 patients aged 20-75 with active moderate-to-severe thyroid eye disease; all received a 24-week tapering course of oral prednisolone and were randomised (2 weeks after starting steroids) to azathioprine or placebo and to orbital RT 20 Gy in 10-12 fractions or sham RT. Minimum follow-up 48 weeks. 103 patients had primary outcome data; 66 (52.4%) withdrew from their allocated treatment.",
    "Rajendram R, Taylor PN, Wilson VJ, Harris N, Morris OC, Tomlinson M, et al. Combined immunosuppression and radiotherapy in thyroid eye disease (CIRTED): a multicentre, 2 x 2 factorial, double-blind, randomised controlled trial. Lancet Diabetes Endocrinol 2018;6(4):299-309. "
    + doi("10.1016/S2213-8587(18)30021-4") + ".",
    ("Primary outcome (binary composite clinical outcome at 48 weeks), intention to treat, adjusted:", [
        "Orbital RT: OR 0.89 (95% CI 0.36-2.23), p=0.80.",
        "Azathioprine: OR 2.56 (0.98-6.66), p=0.05, not significant by the pre-specified threshold; per protocol OR 6.83 (1.66-28.1), p=0.008.",
        "Per-protocol estimate for RT: the abstract gives OR 0.71 (0.26-1.95), p=0.50, while the results section gives OR 1.32 (0.36-4.84), p=0.67 (an inconsistency in the manuscript); neither is significant.",
    ]),
    "Secondary outcomes: no benefit of RT on the ophthalmopathy index (B -0.89, p=0.23), clinical activity score at 12 weeks (p=0.99), total eye score or GO-QoL. Adverse events did not differ.",
    "Conclusion: adding orbital RT to a 24-week course of oral prednisolone gave no short- or long-term benefit. This trial is not in the Cochrane 2012 review or the 2009 meta-analysis above.",
], read=[("author accepted manuscript (Cardiff ORCA)", "https://orca.cardiff.ac.uk/116149/1/Combined%20immunosuppression%20and%20radiotherapy%20%20PETER%20TAYLOR%20The%20Lancet.pdf")],
   tags=["Randomised, double-blind, factorial"])

NG05 = E("Ng 2005 (Hong Kong)", "intravenous then oral glucocorticoids with vs without orbital RT", [
    "Single-blind randomised trial (described by the authors as preliminary), 16 patients with moderate-to-severe Graves' orbitopathy (8 vs 8; 7 analysed in the steroid-only arm). Both arms: intravenous methylprednisolone 500 mg for 3 days, then oral prednisolone 0.7 mg/kg tapered over about 3 months. RT arm: 20 Gy in 10 fractions (lateral opposed 6 MV fields) within 2 weeks.",
    "Ng CM, Choi KL, Ng YW, Tiu SC, Chan MK, Yuen KT, Yuen HKL. Combined orbital irradiation and systemic steroids compared with systemic steroids alone in the management of moderate-to-severe Graves' ophthalmopathy: a preliminary study. Hong Kong Med J 2005;11(5):322-330.",
    "Total eye score better with RT at week 16 (p=0.029), 24 (p=0.006) and 52 (p=0.029). Soft-tissue signs and motility improved in 7/8 vs 2/7 (p=0.04); normal motility 5/8 vs 0/7 (p=0.026). Proptosis unchanged.",
    "Side effects of RT: transient periorbital swelling in 3, temporal hair loss in 3.",
    "NeoRO note: EUGOGO 2021 states that no randomised trial has tested RT with intravenous glucocorticoids; this small trial added RT to an intravenous pulse followed by oral steroids.",
], read=[("full text (HKMJ)", "https://www.hkmj.org/system/files/hkm0510p322.pdf")], tags=["Small randomised trial"])

MARCOCCI01 = E("Marcocci 2001", "orbital RT with intravenous vs oral glucocorticoids for severe Graves' orbitopathy", [
    "Single-blind randomised trial, 82 patients (41 vs 41) with active moderate-to-severe disease; all had orbital RT plus either oral prednisone (100 mg/day tapered over 5 months) or intravenous methylprednisolone (15 mg/kg for 4 cycles, then 7.5 mg/kg for 4 cycles). 12 months of follow-up.",
    "Marcocci C, Bartalena L, Tanda ML, Manetti L, Dell'Unto E, Rocchi R, Barbesino G, Mazzi B, Bartolomei MP, Lepri P, Cartei F, Nardi M, Pinchera A. Comparison of the effectiveness and tolerability of intravenous or oral glucocorticoids associated with orbital radiotherapy in the management of severe Graves' ophthalmopathy: results of a prospective, single-blind, randomized study. J Clin Endocrinol Metab 2001;86(8):3562-3567. "
    + doi("10.1210/jc.86.8.3562") + ", " + pm(11502779) + ".",
    "Responders 87.8% (36/41) with intravenous vs 63.4% (26/41) with oral steroids (p&lt;0.02). Final clinical activity score lower with intravenous steroids (p&lt;0.01).",
    "Side effects 56.1% vs 85.4% (p&lt;0.01); Cushingoid features 5 vs 35. One severe hepatitis in the intravenous arm.",
    "Conclusion: intravenous glucocorticoids with RT were more effective and better tolerated than oral glucocorticoids with RT.",
], read=[("abstract (Insubria repository)", "https://irinsubria.uninsubria.it/handle/11383/1490734")], tags=["Abstract only"])

MARCOCCI91 = E("Marcocci 1991", "orbital RT with high-dose systemic glucocorticoids vs orbital RT alone", [
    "Randomised trial, 30 patients (15 vs 15); 13 per arm analysed at 6-9 months.",
    "Marcocci C, Bartalena L, Bogazzi F, et al. Orbital radiotherapy combined with high dose systemic glucocorticoids for Graves' ophthalmopathy is more effective than radiotherapy alone: results of a prospective randomized study. J Endocrinol Invest 1991;14(10):853-860. "
    + doi("10.1007/BF03347943") + ".",
    "Favourable response 69% (9/13) vs 38% (5/13) (p not given); greater fall in the ophthalmopathy index with the combination (p=0.043). The benefit was mainly in soft tissue and extraocular muscles; severe muscle restriction was not affected.",
], read=[("abstract (Springer)", "https://link.springer.com/doi/10.1007/BF03347943")], tags=["Small randomised trial", "Abstract only"])

BARTALENA83 = E("Bartalena 1983", "orbital cobalt irradiation with systemic corticosteroids vs corticosteroids alone", [
    "48 patients overall (36 combined orbital cobalt RT plus methylprednisolone, 12 steroids alone); only 24 consecutive patients were randomised (12 vs 12). Doses not given in the abstract.",
    "Bartalena L, Marcocci C, Chiovato L, Laddaga M, Lepri G, Andreani D, Cavallacci G, Baschieri L, Pinchera A. Orbital cobalt irradiation combined with systemic corticosteroids for Graves' ophthalmopathy: comparison with systemic corticosteroids alone. J Clin Endocrinol Metab 1983;56(6):1139-1144. "
    + doi("10.1210/jcem-56-6-1139") + ", " + pm(6341388) + ".",
    "Combined arm: excellent response 33%, good 39%, slight 25%, none 3%. Steroid arm: good 33%, slight 50%, none 17%.",
    "Randomised subset: fall in ophthalmopathy index 4.8 vs 3.2 (p&lt;0.05). Conclusion: combined therapy more effective.",
], read=[("abstract (Pavia repository)", "https://iris.unipv.it/handle/11571/441898")], tags=["Partly randomised", "Abstract only"])

GO_DETAILS = HTML("top", """<h4>Details from the abstracts of the trials listed below (checked December 2026)</h4>
<p>The wikibook entries below agree with the abstracts. NeoRO adds the effect sizes the abstracts report:</p>
<ul>
<li><b>Amsterdam 2004 (Prummel, mild disease):</b> 12-month success 23/44 (52%) vs 12/44 (27%), RR 1.9 (95% CI 1.1-3.4), p=0.02. Further treatment needed in 66% vs 84%, p=0.049. Worsening 14% vs 16%. The RT dose is not in the abstract.</li>
<li><b>Amsterdam 1993 (Prummel, prednisone vs RT):</b> success at week 24 in 14 of 28 (prednisone) vs 13 of 28 (RT). Among RT responders, elevation improved from 18.5 to 21.8 degrees (p=0.003). Side effects were more frequent and more severe with prednisone.</li>
<li><b>Mayo 2001 (Gorman):</b> the 42 patients were 42 of 53 consecutive patients; 11 declined.</li>
<li><b>Mainz 2000 (Kahaly):</b> the "(SS)" refers to the 1 Gy weekly arm vs the 2 Gy daily arm (response 67% vs 55%, p=0.007). Improvement in muscle area 78%, 55% and 41% (1 Gy weekly vs 2 Gy daily p=0.002); conjunctivitis 0%, 18% and 36% (p=0.003). The number of patients is not in the abstract.</li>
<li><b>Utrecht 2000 (Mourits):</b> success at week 24 in 18/30 (60%) vs 9/29 (31%) (one sham patient not analysed), RR 1.9 (95% CI 1.0-3.6), p=0.04. Binocular single vision field enlarged in 11/17 vs 2/15.</li>
</ul>
""" + '<p class="src">Read at: ' + a(EUPMC_GO, "abstracts (Europe PMC)") + ".</p>")

LAROCCA = E("Single institution (La Rocca 2025)", "low-dose orbital RT, 10 Gy in 10 or 5 fractions", [
    "Retrospective: 203 patients; 10 Gy in 10 fractions (99) or 10 Gy in 5 fractions (104).",
    "La Rocca M, et al. Orbital radiotherapy for Graves' ophthalmopathy: single institutional experience of efficacy and safety. Diseases 2025;13(2):61. " + doi("10.3390/diseases13020061") + ".",
    "Complete response 46.3%; partial response or stable disease 49.3%; progression 4.4%. Only grade 1-2 acute toxicity.",
], read=[("full text (MDPI)", "https://www.mdpi.com/2079-9721/13/2/61")], tags=["Retrospective (not level 1)"])

WEISSMANN = E("Weissmann et al. (cited in a 2024 review)", "4.8 Gy (0.8 Gy per fraction) vs 20 Gy", [
    "As cited by Verrienti M, Gagliardi I, Valente L, et al. Endocrine 2024;85(2):576-583 (" + doi("10.1007/s12020-024-03788-2") + "): similar improvement with both doses, but retreatment in 13.1% after 4.8 Gy vs 1.7% after 20 Gy. The original study, its design and its size were not read.",
], tags=["Secondary source only"])

GO_TOP = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> EUGOGO (2021) places orbital RT as a second-line treatment for active moderate-to-severe disease, combined with glucocorticoids, especially with diplopia or restricted eye movements (strength 1, moderate quality); first line is intravenous methylprednisolone with mycophenolate. The ATA/ETA consensus (2022) calls RT a preferred treatment when progressive diplopia is the main feature. Both advise caution in diabetes and avoiding RT under 35 years (see <i>Treatment Overview</i>).</li>
<li><b>RT vs sham:</b> sham-controlled trials favour RT for motility and diplopia; the Cochrane review (2012) pooled two of them, RR 1.92 (95% CI 1.27-2.91) for success.</li>
<li><b>RT added to steroids:</b> in the CIRTED factorial trial (2018, 126 patients), adding 20 Gy to 24 weeks of oral prednisolone gave no benefit (OR 0.89, 95% CI 0.36-2.23). Older small trials and two network meta-analyses favour RT combined with steroids, especially intravenous steroids, but the evidence is mostly of low quality (see <i>Randomized</i> and <i>Systematic Review</i>).</li>
<li><b>Dose:</b> 20 Gy in 10 fractions is usual; 1 Gy a week to 20 Gy is equally effective and better tolerated (EUGOGO; Kahaly 2000).</li>
</ul>""")


def graves():
    parts = [GO_TOP]
    parts += after("Treatment_Overview", [EUGOGO, ATA, AAO_GO, GCGBD_GO])
    parts += after("Systematic_Review", [S("top", "More systematic reviews and network meta-analyses (added December 2026)",
                                           [COCHRANE_GO, CHEN_NMA, XU_NMA],
                                           intro="None of these includes the CIRTED trial (2018), listed under Randomized.")])
    parts += after("Randomized", [
        S("top", "More randomised trials (added December 2026)", [CIRTED, NG05, MARCOCCI01, MARCOCCI91, BARTALENA83],
          intro="CIRTED tested RT added to oral steroids; the other four tested RT added to steroids, RT with or without steroids, or intravenous vs oral steroids given with RT."),
        GO_DETAILS,
    ])
    parts += after("Retrospective", [S("top", "Low-dose schedules: non-randomised context (added December 2026)", [LAROCCA, WEISSMANN])])
    write("Eye/Graves",
          "Graves' orbitopathy: EUGOGO 2021, ATA/ETA 2022, AAO 2022 and GCG-BD 2015 guidance; Cochrane 2012 and two network meta-analyses; CIRTED 2018 factorial RCT and 4 older RT-with-steroid RCTs; effect sizes for the listed trials",
          D, parts)


# ================================================================ 2. Vascular brachytherapy

ACC21 = G("top", "ACC/AHA/SCAI 2021 coronary revascularisation guideline: in-stent restenosis (read via an editorial)", [
    ("Restenosis of a drug-eluting stent", "PCI with a second drug-eluting stent.", "Class 1"),
    ("Recurrent in-stent restenosis", "Intracoronary brachytherapy.", "Class 2b (level of evidence not given in the source read)"),
    ("Evidence note", "The editorial notes that no prospective randomised trial has tested intracoronary brachytherapy for restenosis of drug-eluting stents.", ""),
], "Guideline: Lawton JS, et al. 2021 ACC/AHA/SCAI Guideline for Coronary Artery Revascularization. J Am Coll Cardiol 2022;79:e21-e129 (also Circulation 2022). The guideline text itself was NOT read. Classes as given in: Savage MP, Fischman DL. Resistant drug-eluting stent restenosis and resurrection of intracoronary brachytherapy: the Lazarus of contemporary coronary intervention. J Soc Cardiovasc Angiogr Interv 2023;2(1):100566 ("
   + doi("10.1016/j.jscai.2022.100566") + ", " + pm(39132522) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11307968", "editorial, full text (PMC)")
   + ". Secondary source only. The 2018 ESC/EACTS revascularisation guideline was opened, but its restenosis section could not be read.")

SCRIPPS = E("SCRIPPS", "intracoronary iridium-192 vs placebo after stenting for restenosis", [
    "Randomised (method not stated in the summary), placebo-controlled; 55 patients with restenosis (26 Ir-192, 29 placebo), all stented. Dose 8 Gy to the farthest target, maximum 30 Gy to the nearest. Mean follow-up 12.2 months; angiography in 96% at 6.7 months.",
    "Teirstein PS, et al. Catheter-based radiotherapy to inhibit restenosis after coronary stenting. N Engl J Med 1997;336:1697-1703.",
    "Angiographic restenosis 17% vs 54% (p=0.01); late loss 0.38 vs 1.03 mm (p=0.03); minimal luminal diameter 2.43 vs 1.85 mm (p=0.02); death, MI, stent thrombosis or target lesion revascularisation 15% vs 48% (p=0.01).",
    "One stent thrombosis (ticlopidine stopped on day 3).",
], read=[("ACC trial summary", "https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2010/02/23/19/19/SCRIPPS")], tags=["Randomised", "Secondary source only"])

WRIST = E("WRIST", "iridium-192 gamma vs placebo ribbon for in-stent restenosis", [
    "Randomised, placebo-controlled; 130 patients with in-stent restenosis of native coronary arteries or saphenous vein grafts.",
    "Waksman R, et al. Circulation 2000;101:2165-2171.",
    "At 6 months: binary restenosis 19% vs 58% (p=0.001); late loss index 0.16 vs 0.70 (p=0.0001); MACE 29.2% vs 67.6% (p&lt;0.001); target vessel revascularisation 26.1% vs 67.6% (p&lt;0.001); target lesion revascularisation 13.8% vs 63.1%.",
    "Edge restenosis was seen in the RT arm.",
], read=[("ACC trial summary", "https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2010/02/23/19/26/WRIST")], tags=["Randomised", "Secondary source only"])

GAMMA1 = E("GAMMA-1", "iridium-192 gamma vs placebo ribbon for in-stent restenosis", [
    "Double-blind multicentre randomised trial; 252 patients with in-stent restenosis (131 Ir-192, 121 placebo).",
    "Leon MB, Teirstein PS, Moses JW, Tripuraneni P, Lansky AJ, Jani S, Wong SC, Fish D, Ellis S, Holmes DR, Kereiakes D, Kuntz RE. Localized intracoronary gamma-radiation therapy to inhibit the recurrence of restenosis after stenting. N Engl J Med 2001, issue 4, pages 250-256, 25 January 2001 (volume number not shown on the page read).",
    "At 9 months: death, MI or target lesion revascularisation 28.2% vs 43.8% (p=0.02), driven by fewer revascularisations.",
    "Late thrombosis 5.3% vs 0.8% (p=0.07); late MI 9.9% vs 4.1% (p=0.09). Late thrombosis occurred only in irradiated patients who had stopped antiplatelet therapy and had received new stents.",
], read=[("abstract (Mayo Clinic)", "https://mayoclinic.elsevierpure.com/en/publications/localized-intracoronary-gamma-radiation-therapy-to-inhibit-the-re")], tags=["Randomised, double-blind", "Abstract only"])

START = E("START", "strontium-90/yttrium-90 beta vs placebo for in-stent restenosis", [
    "Randomised, blinded, multicentre; 476 patients (244 Sr-90/Y-90, 232 placebo). 18.4 Gy (vessels 2.70-3.35 mm) or 23.0 Gy (3.36-4.0 mm) at 2 mm.",
    "Popma JJ, Suntharalingam M, Lansky AJ, et al. Randomized trial of 90Sr/90Y beta-radiation versus placebo control for treatment of in-stent restenosis. Circulation 2002;106:1090-1096.",
    "At 8 months: target vessel revascularisation 17.0% vs 26.8% (p=0.015); death, MI or target vessel revascularisation 19.1% vs 28.7% (p=0.024); binary restenosis (analysis segment) 28.8% vs 45.2% (p=0.001).",
    "Stent thrombosis 1 vs 1.",
], read=[("ACC trial summary", "https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2010/02/23/19/17/Randomized-Trial-of-90Sr90Y-betaRadiation-Versus-Placebo-Control-for-Treatment-of-InStent-Restenosis")],
   tags=["Randomised", "Secondary source only"])

INHIBIT = E("INHIBIT", "phosphorus-32 beta vs placebo for in-stent restenosis of native coronary arteries", [
    "Randomised, placebo-controlled; 332 patients; P-32 source with a centering catheter and afterloader. Mean follow-up 9 months.",
    "Waksman R, et al. Lancet 2002;359(9306):551-557.",
    "Death, Q-wave MI or target lesion revascularisation 14% vs 31% (56% relative reduction, p=0.0002); binary restenosis 26% vs 52% (p=0.0003).",
], read=[("ACC trial summary", "https://www.acc.org/Latest-in-Cardiology/Clinical-Trials/2010/02/23/19/08/INHIBIT")], tags=["Randomised", "Secondary source only"])

TAXUS_LT = E("TAXUS V ISR: full 9-month figures and 2-year follow-up", "paclitaxel-eluting stent vs vascular brachytherapy for bare-metal stent restenosis", [
    "396 patients (VBT 201, paclitaxel-eluting stent 195). 9-month figures (ACC summary): ischaemia-driven target vessel revascularisation 17.5% vs 10.5% (p=0.046); MACE 20.1% vs 11.5% (p=0.02); binary restenosis 31.2% vs 14.5% (p&lt;0.001); MI 4.6% vs 3.7%.",
    "2-year report: Ellis SG, O'Shaughnessy CD, Martin SL, Kent K, McGarry T, Turco MA, Kereiakes DJ, Popma JJ, Friedman M, Koglin J, Stone GW. Two-year clinical outcomes after paclitaxel-eluting stent or brachytherapy treatment for bare metal stent restenosis: the TAXUS V ISR trial. Eur Heart J 2008;29(13):1625-1634. "
    + pm(18556716) + ".",
    "At 24 months (stent vs VBT): target lesion revascularisation 10.1% vs 21.6% (p=0.003); target vessel revascularisation 18.1% vs 27.5% (p=0.03); target lesion revascularisation between 9 and 24 months 5.3% vs 10.3% (p=0.07). Death, MI and target vessel thrombosis did not differ significantly.",
], read=[("9-month ACC summary", "https://www.acc.org/latest-in-cardiology/clinical-trials/2010/02/23/19/24/taxus-v-isr"),
         ("2-year abstract (BVS)", "https://pesquisa.bvsalud.org/bvsintegralidade/resource/pt/mdl-18556716")],
   tags=["Randomised phase III", "Abstract and secondary summary"])

SISR_LT = E("SISR: full 9-month figures and 3-year follow-up", "sirolimus-eluting stent vs vascular brachytherapy for bare-metal stent restenosis", [
    "Randomised 2:1, 384 patients (sirolimus-eluting stent 259, VBT 125). 9-month figures (ACC summary), stent vs VBT: target vessel failure 12.4% vs 21.6% (p=0.023); target lesion revascularisation 8.5% vs 19.2% (p=0.004); target vessel revascularisation 10.8% vs 21.6% (p=0.008); 6-month binary restenosis 19.8% vs 29.5% (p=0.067).",
    "3-year report: Holmes DR, Teirstein PS, Satler L, Sketch MH, Popma JJ, Mauri L, Wang HP, Schleckser PA, Cohen SA; SISR Investigators. 3-year follow-up of the SISR trial. JACC Cardiovasc Interv 2008;1(4):439-448. "
    + doi("10.1016/j.jcin.2008.05.010") + ".",
    "At 3 years: freedom from target lesion revascularisation 81.0% vs 71.6% (log-rank p=0.018); freedom from target vessel revascularisation 78.2% vs 68.8% (p=0.022); target vessel failure and MACE favoured the stent but were not significant; stent thrombosis 3.5% vs 2.4% (p=0.758).",
], read=[("9-month ACC summary", "https://www.acc.org/latest-in-cardiology/clinical-trials/2010/02/23/19/21/sisr"),
         ("3-year abstract (Duke)", "https://scholars.duke.edu/publication/798586")],
   tags=["Randomised phase III", "Abstract and secondary summary"])

OLIVER = E("Oliver 2008 meta-analysis", "vascular brachytherapy and drug-eluting stents for coronary in-stent restenosis", [
    "Meta-analysis of 14 randomised trials, 3,103 patients: 11 VBT vs balloon or selective bare-metal stent, 1 drug-eluting stent vs control, 2 VBT vs drug-eluting stent.",
    "Oliver LN, Buttner PG, Hobson H, Golledge J. A meta-analysis of randomised controlled trials assessing drug-eluting stents and vascular brachytherapy in the treatment of coronary artery in-stent restenosis. Int J Cardiol 2008;126(2):216-223.",
    ("VBT vs control, intermediate follow-up:", [
        "Target vessel revascularisation RR 0.59 (95% CI 0.50-0.68); target lesion revascularisation RR 0.42 (0.33-0.55); MACE RR 0.58 (0.51-0.67); binary restenosis RR 0.51 (0.44-0.59); late loss -0.73 mm (-0.91 to -0.55).",
        "Death RR 1.3 (0.73-2.4) and MI RR 1.2 (0.86-1.7), not significant.",
        "Long-term MACE (5 studies) RR 0.72 (0.61-0.85).",
    ]),
    "Drug-eluting stent vs VBT (2 trials, about 9 months): revascularisation OR 0.51 (0.36-0.71); MACE OR 0.55 (0.39-0.79); restenosis OR 0.57 (0.40-0.81); death and MI not significant.",
    "Conclusion: VBT improves long-term outcome compared with bare-metal stent or balloon treatment of in-stent restenosis; drug-eluting stents appear at least as good, with limited follow-up.",
], read=[("abstract (James Cook University)", "https://researchonline.jcu.edu.au/6431/"), ("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2435504")], tags=["Meta-analysis"])

SIONTIS = E("Siontis 2015 network meta-analysis", "percutaneous strategies for coronary in-stent restenosis", [
    "Network meta-analysis of 27 randomised trials, 5,923 patients; follow-up 6-60 months.",
    "Siontis GCM, Stefanini GG, Mavridis D, Siontis KC, Alfonso F, Perez-Vizcayno MJ, Byrne RA, Kastrati A, Meier B, Salanti G, Juni P, Windecker S. Percutaneous coronary interventional strategies for treatment of in-stent restenosis: a network meta-analysis. Lancet 2015;386(9994):655-664. "
    + doi("10.1016/S0140-6736(15)60657-2") + ", " + pm(26334160) + ".",
    "Everolimus-eluting stents ranked best for percent diameter stenosis: vs VBT -19.2% (95% CI -28.2 to -10.4); vs drug-coated balloon -9.0% (-15.8 to -2.2). Drug-coated balloons ranked second. VBT was inferior to everolimus-eluting stents (the abstract gives no revascularisation figure for VBT).",
], read=[("abstract (TU Munich)", "https://portal.fis.tum.de/en/publications/percutaneous-coronary-interventional-strategies-for-treatment-of-/")],
   tags=["Network meta-analysis", "Abstract only"])

AJC25 = E("Single centre (Am J Cardiol 2025)", "intracoronary brachytherapy for in-stent restenosis, 2014-2023", [
    "Retrospective: 343 patients, 502 lesions. Outcomes of intracoronary brachytherapy for in-stent restenosis. Am J Cardiol 2025;244:89-98. " + doi("10.1016/j.amjcard.2025.02.024") + ", " + pm(40157830) + " (authors not shown on the page read).",
    "3-year target lesion failure 36.4%, target vessel MI 17.2%, MACE 45.6%. Higher dose, lower target lesion failure (adjusted HR 0.73 per 10 Gy, 95% CI 0.54-0.93, p=0.048). Repeat brachytherapy did worse (log-rank p=0.008).",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/40157830/")], tags=["Retrospective (not level 1)", "Abstract only"])

DES_ISR_SERIES = E("Series cited in the 2023 editorial", "brachytherapy for restenosis of drug-eluting stents", [
    "Ho et al. (Cleveland Clinic, 330 patients): target lesion failure 18% at 1 year and 46% at 3 years (33%, 47% and 60% for 1, 2 and 3 or more stent layers).",
    "Varghese et al. (328 patients with 2 or more drug-eluting stent layers): 1-year MACE 13.2% with brachytherapy vs 28.2% without (p=0.01).",
    "Both as cited by Savage and Fischman (2023); the original papers were not read.",
], read=[("editorial, full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11307968")], tags=["Observational", "Secondary source only"])

COCHRANE_PAD = E("Cochrane review (Andras 2014)", "intravascular brachytherapy for peripheral vascular disease", [
    "Systematic review: 8 randomised trials, 1,090 participants, all femoropopliteal (none iliac); angioplasty with or without stenting plus brachytherapy vs angioplasty with or without stenting. Update of the 2002 review; marked stable in 2019.",
    "Andras A, Hansrani M, Stewart M, Stansby G. Intravascular brachytherapy for peripheral vascular disease. Cochrane Database Syst Rev 2014;(1):CD003504. " + doi("10.1002/14651858.CD003504.pub2") + ".",
    ("Outcomes:", [
        "Restenosis: 6 months OR 0.27 (95% CI 0.11-0.66, n=562, p=0.004); 12 months OR 0.44 (0.28-0.68, n=375, p=0.0002); 24 months OR 0.41 (0.21-0.78, n=164, p=0.007).",
        "Occlusion after more than 3 months more frequent with brachytherapy: OR 11.46 (1.44-90.96, n=363, p=0.02); no difference before 1 month or at 12 months.",
        "24-month cumulative patency OR 2.36 (1.36-4.10, n=222, p=0.002). Target lesion revascularisation at 6 months OR 0.51 (0.27-0.97, p=0.04), not significant at 12 or 24 months. Ankle-brachial index at 12 months mean difference 0.08 (0.02-0.14).",
        "No difference in limb loss, death or complications.",
    ]),
    "Trials of moderate quality. Conclusion: limited evidence; adequately powered trials, comparisons with drug-eluting balloons and stents, and cost-effectiveness data are needed before widespread use.",
], read=[("abstract (Cochrane Library)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD003504.pub2/pdf/CDSR/CD003504/CD003504_abstract.pdf")],
   tags=["Cochrane systematic review", "Abstract only"])

VIENNA2 = E("Vienna-2, 5-year follow-up", "femoropopliteal angioplasty with vs without endovascular brachytherapy", [
    "Randomised trial, 102 patients (51 angioplasty plus Ir-192 12 Gy at 3 mm without centering, 51 angioplasty alone); long femoropopliteal lesions (mean 8.1 cm), no stents. 5-year follow-up complete.",
    "Wolfram RM, Budinsky AC, Pokrajac B, Potter R, Minar E. Endovascular brachytherapy for prophylaxis of restenosis after femoropopliteal angioplasty: five-year follow-up, prospective randomized study. Radiology 2006;240(3):878-884. " + doi("10.1148/radiol.2403050883") + ".",
    "Restenosis at 6 months 29.4% vs 56.9% (p&lt;0.05; absolute reduction 27.5%). Recurrence at 5 years 72.5% vs 72.5% (p&gt;0.99; log-rank p=0.86). Time to recurrence 17.5 vs 7.4 months (p&lt;0.05).",
    "Conclusion: brachytherapy delays but does not prevent restenosis (late catch-up).",
], read=[("abstract (RSNA)", "https://pubs.rsna.org/doi/full/10.1148/radiol.2403050883")], tags=["Randomised", "Abstract only"])

VIENNA23 = E("Vienna-2 and -3 by lesion type", "de novo vs recurrent femoropopliteal lesions", [
    "Analysis of 199 patients from two Vienna randomised trials (100 angioplasty plus brachytherapy, 99 angioplasty alone), split by lesion type.",
    "Wolfram RM, Budinsky AC, Pokrajac B, Potter R, Minar E. Endovascular brachytherapy: restenosis in de novo versus recurrent lesions of femoropopliteal artery - the Vienna experience. Radiology 2005;236(1):338-342. " + doi("10.1148/radiol.2361040084") + ".",
    "12-month recurrence: de novo lesions 36% vs 44% (p=0.32); recurrent lesions 26% vs 71% (p=0.004).",
], read=[("abstract (RSNA)", "https://pubs.rsna.org/doi/full/10.1148/radiol.2361040084")], tags=["Subgroup analysis of randomised trials", "Abstract only"])

VBT_TOP = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Bare-metal stent restenosis:</b> placebo-controlled trials (SCRIPPS, WRIST, GAMMA-1, START, INHIBIT) showed that brachytherapy roughly halved restenosis and repeat revascularisation; a meta-analysis of 11 such trials gave RR 0.42 for target lesion revascularisation. Late thrombosis was a problem when antiplatelet therapy stopped early.</li>
<li><b>Drug-eluting stents replaced it:</b> in TAXUS V ISR and SISR, drug-eluting stents gave fewer revascularisations than brachytherapy, and the gap persisted at 2 and 3 years. A 2015 network meta-analysis ranked everolimus-eluting stents best and brachytherapy below them.</li>
<li><b>Current role:</b> recurrent restenosis inside drug-eluting stents. The 2021 ACC/AHA/SCAI guideline gives intracoronary brachytherapy a Class 2b recommendation for recurrent in-stent restenosis (read only via a 2023 editorial). No randomised trial has tested brachytherapy for drug-eluting stent restenosis; the data are observational.</li>
<li><b>Peripheral arteries:</b> a Cochrane review (8 trials) found less femoropopliteal restenosis up to 2 years but more late occlusion, and Vienna-2 showed the benefit was lost by 5 years.</li>
</ul>""")


def vbt():
    parts = [VBT_TOP, ACC21,
             S("top", "Peripheral (femoropopliteal) arteries (added December 2026)", [COCHRANE_PAD, VIENNA2, VIENNA23],
               intro="The wikibook page covers only coronary arteries. These are the randomised data for endovascular brachytherapy after femoropopliteal angioplasty.")]
    parts += after("In-stent_restenosis", [
        S("top", "Meta-analyses (added December 2026)", [OLIVER, SIONTIS]),
        S("top", "Placebo-controlled randomised trials in bare-metal stent restenosis (added December 2026)", [SCRIPPS, WRIST, GAMMA1, START, INHIBIT],
          intro="Several of these were read only in American College of Cardiology trial summaries, as tagged."),
        S("top", "Longer follow-up of the drug-eluting stent trials listed below (added December 2026)", [TAXUS_LT, SISR_LT],
          intro="The wikibook figures for TAXUS V ISR (17% vs 10%; 20% vs 11%) and SISR (19% vs 8%) agree with the trial summaries."),
        S("top", "Brachytherapy for restenosis of drug-eluting stents: observational data", [AJC25, DES_ISR_SERIES],
          intro="Context only; no randomised trial exists in this setting."),
    ])
    write("Benign/Vascular_Brachytherapy",
          "Vascular brachytherapy: 5 placebo-controlled ISR RCTs (SCRIPPS, WRIST, GAMMA-1, START, INHIBIT); TAXUS V ISR 2-year and SISR 3-year results; Oliver 2008 and Siontis 2015 meta-analyses; ACC/AHA/SCAI 2021 Class 2b (via editorial); peripheral Cochrane 2014 and Vienna trials",
          D, parts)

    rparts = [HTML("top", "<p>NeoRO added the placebo-controlled coronary trials, the long-term results of the drug-eluting stent trials, the meta-analyses and the peripheral randomised evidence in December 2026. The summary of where the evidence stands, the guideline position and the observational data for drug-eluting stent restenosis are on the main " + VBT + " page.</p>"),
              S("top", "In-stent restenosis: brachytherapy vs placebo (added December 2026)", [SCRIPPS, WRIST, GAMMA1, START, INHIBIT]),
              S("top", "Peripheral (femoropopliteal) arteries (added December 2026)", [COCHRANE_PAD, VIENNA2, VIENNA23])]
    rparts += after("In-stent_restenosis:_VBT_vs._drug-eluting_stents", [
        S("top", "Meta-analyses (added December 2026)", [OLIVER, SIONTIS]),
        S("top", "Longer follow-up of the trials listed below (added December 2026)", [TAXUS_LT, SISR_LT]),
    ])
    write("Benign/Vascular_Brachytherapy/Randomized",
          "Vascular brachytherapy level I evidence: SCRIPPS, WRIST, GAMMA-1, START, INHIBIT; TAXUS V ISR 2-year and SISR 3-year follow-up; Oliver 2008 and Siontis 2015 meta-analyses; Cochrane 2014 peripheral review and Vienna-2 5-year RCT",
          D, rparts)


# ================================================================ 3. Pterygium (new page)

ZENG = E("Zeng 2017 network meta-analysis", "adjuvants after pterygium excision: bevacizumab, mitomycin C, 5-fluorouracil, beta-RT", [
    "Systematic review and network meta-analysis of 34 randomised trials, 2,483 patients. Beta-RT was tested in 3 trials (2 against placebo, 98 vs 96 patients; 1 against mitomycin C).",
    "Zeng W, Liu Z, Dai H, Yan M, Luo H, Ke M, Cai X. Anti-fibrotic, anti-VEGF or radiotherapy treatments as adjuvants for pterygium excision: a systematic review and network meta-analysis. BMC Ophthalmol 2017;17:211. "
    + doi("10.1186/s12886-017-0601-5") + ", " + pm(29178848) + ".",
    ("Recurrence, beta-RT vs placebo:", [
        "Bayesian network estimate OR 0.17 (95% credible interval 0.04-0.69); direct pairwise OR 0.12 (95% CI 0.01-1.03).",
        "Primary pterygium OR 0.10 (0.02-0.40); bare sclera excision OR 0.17 (0.01-0.42); with conjunctival autograft OR 0.33 (0.04-2.31, not significant).",
        "Mitomycin C vs beta-RT: no significant difference.",
    ]),
    "Complications of beta-RT were not reported. The discussion describes doses of about 25 Gy with bare sclera excision and about 10 Gy with conjunctival autograft.",
    "Conclusion: bevacizumab, mitomycin C and beta-RT probably reduce recurrence compared with placebo; mitomycin C may give the lowest recurrence; the quality of evidence is low.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5702200")], tags=["Network meta-analysis"])

JS04 = E("Jurgenliemk-Schulz 2004 (multicentre)", "single 25 Gy strontium-90 beta-irradiation vs sham after bare sclera excision", [
    "Multicentre, double-blind randomised trial, February 1998 - September 2002. 96 eyes with primary pterygium randomised, 86 analysed. Bare sclera excision, then within 24 hours a single 25 Gy Sr-90 dose to the scleral surface (44 eyes) or a sham applicator (42 eyes). Mean follow-up 18 months.",
    "Jurgenliemk-Schulz IM, et al. Prevention of pterygium recurrence by postoperative single-dose beta-irradiation: a prospective randomized clinical double-blind trial. Int J Radiat Oncol Biol Phys 2004;59(4):1138-1147. "
    + doi("10.1016/j.ijrobp.2003.12.021") + ", " + pm(15234049) + ".",
    "Recurrence in 3 eyes after beta-RT (local control 93.2%) vs 28 after sham (local control 33.3%); no p value in the abstract.",
    "No major complications.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15234049&format=json&resultType=core"),
         ("Utrecht University record", "https://research-portal.uu.nl/en/publications/prevention-of-pterygium-recurrence-by-postoperative-single-dose-%CE%B2/")],
   tags=["Randomised, double-blind", "Abstract only"])

VIANI_CAG = E("Viani 2012, conjunctival autograft trial", "conjunctival autograft with vs without a single 10 Gy strontium-90 dose", [
    "Single-centre randomised trial: 116 eyes with primary pterygium, 108 analysed (54 vs 54). Conjunctival autograft plus a single 10 Gy Sr-90 dose within 24 hours vs autograft alone. Mean follow-up 18 months (8-33).",
    "Viani GA, Fonseca EC, De Fendi LI, Rocha EM. Conjunctival autograft alone or combined with adjuvant beta-radiation? A randomized clinical trial. Int J Radiat Oncol Biol Phys 2012;82(3):e507-e511. "
    + doi("10.1016/j.ijrobp.2011.06.1988") + ", " + pm(22284040) + ".",
    "Recurrence 5 vs 12; crude control 90.8% vs 78%, p=0.032.",
    "Hyperaemia, graft dehiscence and dellen were more frequent with autograft alone (p&lt;0.05); cosmesis and symptoms were better with beta-RT.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22284040&format=json&resultType=core")],
   tags=["Randomised", "Abstract only"])

VIANI_FX = E("Viani 2012, fractionation trial", "strontium-90 35 Gy in 7 fractions of 5 Gy vs 20 Gy in 10 fractions of 2 Gy after bare sclera excision", [
    "Randomised trial, February 2006 - July 2007: 200 patients, 216 pterygia; 35 Gy in 7 fractions of 5 Gy (112) vs 20 Gy in 10 fractions of 2 Gy (104), started within 3 days of surgery.",
    "Viani GA, De Fendi LI, Fonseca EC, Stefano EJ. Low or high fractionation dose beta-radiotherapy for pterygium? A randomized clinical trial. Int J Radiat Oncol Biol Phys 2012;82(2):e181-e185. "
    + doi("10.1016/j.ijrobp.2010.11.017") + ", " + pm(21596485) + ".",
    "3-year local control 93.8% vs 92.3% (p=0.616).",
    "The low-dose arm had better cosmesis (p=0.034) and less photophobia (p=0.02), irritation (p=0.001) and scleromalacia (p=0.017).",
    "Conclusion: 20 Gy in 10 fractions is as effective, with fewer side effects.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21596485&format=json&resultType=core")],
   tags=["Randomised", "Abstract only"])

DEKEIZER = E("de Keizer 1997", "free conjunctival autograft vs postoperative strontium-90 beta-irradiation", [
    "Partly randomised, small study (57 eyes). Dose not given in the abstract.",
    "de Keizer RJ. Pterygium excision with free conjunctival autograft (FCG) versus postoperative strontium 90 (90Sr) beta-irradiation. Int Ophthalmol 1997;21(6):335-341. " + doi("10.1023/a:1006070503345") + ", " + pm(9869343) + ".",
    "Primary pterygia: recurrence 2/31 (6.4%) after autograft vs 0% after Sr-90. Recurrent pterygia: 1/8 vs 1/7.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:9869343&format=json&resultType=core")],
   tags=["Partly randomised", "Abstract only"])

BEKIBELE = E("Bekibele 2004", "5-fluorouracil vs beta-irradiation", [
    "Retrospective matched comparison. Bekibele CO, et al. 5-fluorouracil vs. beta-irradiation in the prevention of pterygium recurrence. Int J Clin Pract 2004;58(10):920-923. " + pm(15587769) + ".",
    "Recurrence 25.9% with 5-fluorouracil vs 22.5% with beta-irradiation, not significant.",
], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15587769&format=json&resultType=core")],
   tags=["Retrospective (not level 1)", "Abstract only"])


def pterygium():
    intro = ("<p>This is a NeoRO page, written in December 2026; the wikibook's " + BENIGN + " index links to it, but the wikibook has no page on pterygium. "
             "Pterygium is a wing-shaped growth of conjunctiva onto the cornea. After surgical excision it often regrows, and a single dose or a short course of strontium-90 beta-irradiation to the bare sclera "
             "has been used to prevent that. The randomised trials, one network meta-analysis and one retrospective comparison are below.</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> NeoRO found no guideline that recommends or rejects beta-irradiation. The American Academy of Ophthalmology technology assessment on adjuvants in pterygium surgery (2013) does not address beta-irradiation on its summary page.</li>
<li><b>After bare sclera excision:</b> in a double-blind trial, a single 25 Gy Sr-90 dose cut recurrence from 28 to 3 eyes (local control 33.3% vs 93.2%). A network meta-analysis (34 trials, 3 with beta-RT) found less recurrence than placebo (OR 0.17), with low-quality evidence and no reported complication data.</li>
<li><b>With a conjunctival autograft:</b> one trial found better control with an added 10 Gy (90.8% vs 78%, p=0.032); in the meta-analysis the benefit with an autograft was not significant (OR 0.33, 95% CrI 0.04-2.31).</li>
<li><b>Dose:</b> 20 Gy in 10 fractions controlled recurrence as well as 35 Gy in 7 fractions (3-year local control 92.3% vs 93.8%), with fewer side effects such as scleromalacia.</li>
</ul>""")
    guide = HTML("top", "<h4>Guideline search</h4><p>No radiation oncology or ophthalmology guideline recommendation on beta-irradiation for pterygium was found in December 2026. "
                 "The American Academy of Ophthalmology Ophthalmic Technology Assessment (Kaufman SC, Jacobs DS, Lee WB, Deng SX, Rosenblatt MI, Shtein RM. Options and adjuvants in surgery for pterygium: a report by the American Academy of Ophthalmology. Ophthalmology 2013;120(1):201-208) "
                 "included 51 randomised trials (search to January 2011), but its summary page does not mention beta-irradiation.</p>"
                 '<p class="src">Read at: ' + a("https://www.aao.org/education/ophthalmic-technology-assessment/options-adjuvants-in-surgery-pterygium-ota-2", "AAO summary page") + ".</p>")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', guide,
        '<h2 id="Meta-analysis">Meta-analysis</h2>', S("top", "", [ZENG]),
        '<h2 id="Randomized">Randomised trials</h2>',
        S("top", "Beta-irradiation vs no irradiation", [JS04, VIANI_CAG, DEKEIZER]),
        S("top", "Dose and fractionation", [VIANI_FX]),
        '<h2 id="Non-randomized">Non-randomised comparison</h2>', S("top", "", [BEKIBELE], intro="Context only."),
        "<p>Other benign eye conditions on NeoRO: " + GRAVES + ", " + PSEUDO + ", " + AMD + ".</p>",
    ]
    write_page("Pterygium", "Radiation Oncology/Pterygium",
               "New NeoRO page: pterygium. Postoperative Sr-90 beta-irradiation: Jurgenliemk-Schulz 2004 double-blind RCT, Viani 2012 RCTs (with autograft; 20 Gy/10 vs 35 Gy/7), de Keizer 1997; Zeng 2017 network meta-analysis; no guideline found",
               D, parts)


# ================================================================ 4. Orbital pseudotumour (new page)

FIONDA = E("Fionda 2021 systematic review", "radiotherapy for orbital pseudotumour (idiopathic orbital inflammation)", [
    "Systematic review of 19 studies (1978-2018), 241 patients; search to September 2020. All the included studies were case series.",
    "Fionda B, Pagliara MM, Lancellotta V, Sammarco MG, Casa C, Savino G, Deodato F, Morganti AG, Gambacorta MA, Tagliaferri L, Blasi MA. The role of radiotherapy in orbital pseudotumor: a systematic review of literature. Ocul Immunol Inflamm 2021 (published online; issue and pages not confirmed). "
    + doi("10.1080/09273948.2020.1871493") + ", " + pm(33561371) + ".",
    "Response 74-100%; median recurrence 10%. Median total dose 20 Gy (mean 21 Gy, range 4-36 Gy), mostly in 2 Gy fractions. Toxicity was not reported in the abstract.",
    "Conclusion: response rates are good, but response criteria and outcomes vary; chronic pain and permanent deficits were often not assessed; prospective studies are needed.",
], read=[("abstract (University of Bologna)", "https://cris.unibo.it/handle/11585/867236")], tags=["Systematic review of case series", "Abstract only"])

CHEN_IGG4 = E("Southern China cohort (Chen 2021)", "IgG4-related and other idiopathic orbital inflammatory disease", [
    "Retrospective cohort of 165 patients with biopsy-proven idiopathic orbital inflammatory disease. RT 20-24 Gy was given to 10 patients with refractory or residual disease (4 IgG4-positive); 5 of the 10 relapsed.",
    "Chen J, Zhang P, Ye H, et al. Clinical features and outcomes of IgG4-related idiopathic orbital inflammatory disease: from a large southern China-based cohort. Eye 2021;35:1248-1255. " + doi("10.1038/s41433-020-1083-x") + ".",
    "The recurrence-free proportion was lower when RT was added than after surgery and steroids (p=0.011), but RT was given to selected refractory cases, so the comparison is confounded.",
    "Authors: the efficacy of RT is uncertain; its role is in steroid failure or intolerance.",
], read=[("full text (Nature)", "https://www.nature.com/articles/s41433-020-1083-x.pdf")], tags=["Retrospective (not level 1)"])


def pseudotumor():
    intro = ("<p>This is a NeoRO page, written in December 2026; the wikibook's " + BENIGN + " index links to it, but the wikibook has no page on orbital pseudotumour. "
             "Orbital pseudotumour (idiopathic orbital inflammation) is a non-infective inflammation of the orbit; first-line treatment is usually corticosteroids, and low-dose RT has been used when steroids fail or cannot be tolerated. "
             "IgG4-related orbital disease is a related entity. For thyroid eye disease, see " + GRAVES + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No guideline and no randomised trial</b> of RT for orbital pseudotumour was found. Whether the 2015 international consensus guidance on IgG4-related disease mentions RT was not checked.</li>
<li><b>Best evidence:</b> a systematic review of 19 case series (241 patients) reports responses in 74-100% and a median recurrence rate of 10%, with a median dose of 20 Gy, mostly in 2 Gy fractions. Outcome reporting is inconsistent.</li>
<li><b>IgG4-related disease:</b> only retrospective series; in one cohort, 5 of 10 patients given 20-24 Gy for refractory disease relapsed.</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>',
        "<p>No guideline recommendation on RT for orbital pseudotumour was found in December 2026.</p>",
        '<h2 id="Systematic_review">Systematic review</h2>', S("top", "", [FIONDA]),
        '<h2 id="IgG4">IgG4-related orbital disease</h2>', S("top", "", [CHEN_IGG4], intro="Context only."),
        "<p>Other benign eye conditions on NeoRO: " + GRAVES + ", " + PTERYG + ", " + AMD + ", " + HEMANG + " (choroidal haemangioma).</p>",
    ]
    write_page("Orbital_pseudotumor", "Radiation Oncology/Orbital pseudotumor",
               "New NeoRO page: orbital pseudotumour (idiopathic orbital inflammation). Fionda 2021 systematic review of case series; IgG4-related orbital disease cohort (Chen 2021); no guideline or RCT found",
               D, parts)


# ================================================================ 5. Neovascular AMD (new page)

NICE24 = G("top", "NICE HTG24 (formerly IPG49, 2004): radiotherapy for age-related macular degeneration", [
    ("Recommendation", "\"Current evidence shows radiotherapy for age-related macular degeneration to have little efficacy. There are also concerns about its safety. It is suitable for use only within good quality research studies...\"", "Research only"),
    ("Status", "Issued 24 March 2004 as IPG49; moved to the HTG series in January 2026 without change. It predates STAR.", ""),
], "From: National Institute for Health and Care Excellence. Radiotherapy for age-related macular degeneration (HTG24). Read at: "
   + a("https://www.nice.org.uk/guidance/htg24/resources/radiotherapy-for-agerelated-macular-degeneration-pdf-50266385308357", "NICE guidance (PDF)") + ".")

NICE279 = G("top", "NICE HTG279 (formerly IPG415, 2011): epiretinal brachytherapy for wet AMD", [
    ("Recommendation", "The evidence on efficacy is inadequate; the procedure should be used only in research.", "Research only"),
    ("Status", "Issued 16 December 2011 as IPG415; moved to the HTG series in January 2026 without change. NeoRO found no NICE guidance specific to stereotactic RT after STAR.", ""),
], "From: National Institute for Health and Care Excellence. Epiretinal brachytherapy for wet age-related macular degeneration (HTG279). Read at: "
   + a("https://www.nice.org.uk/guidance/htg279/resources/epiretinal-brachytherapy-for-wet-agerelated-macular-degeneration-pdf-1809590069203909", "NICE guidance (PDF)") + ". Summarised in NeoRO's words.")

STAR24 = E("STAR (30 UK NHS hospitals; NCT02243878), 2-year primary report", "single 16 Gy stereotactic RT vs sham, both with ranibizumab as needed, for chronic active neovascular AMD", [
    "Pivotal randomised (2:1), double-masked, sham-controlled device trial, January 2015 - December 2019. 411 patients (274 stereotactic RT, 137 sham); 241 vs 118 in the primary analysis. Age 50 or over, chronic active neovascular AMD with at least 3 previous anti-VEGF injections; diabetes and lesions over 4 mm excluded. Stereotactic RT: single 16 Gy as three 5.33 Gy beams through the pars plana (robotic IRay/Oraya device). Both arms had ranibizumab 0.5 mg as needed.",
    "Jackson TL, Desai R, Wafa HA, Wang Y, Peacock J, Peto T, et al. Stereotactic radiotherapy for neovascular age-related macular degeneration (STAR): a pivotal, randomised, double-masked, sham-controlled device trial. Lancet 2024;404(10447):44-54. "
    + doi("10.1016/S0140-6736(24)00687-1") + ".",
    ("Outcomes at 96 weeks:", [
        "Primary: ranibizumab injections 10.7 (SD 6.3) vs 13.3 (SD 5.8); adjusted difference -2.9 (95% CI -4.2 to -1.6), p&lt;0.0001 (22% fewer).",
        "Best-corrected visual acuity (non-inferiority margin 5 letters): adjusted difference -1.7 letters (95% CI -4.2 to 0.8), p=0.17; non-inferiority met. (The paper's text and Table 2 give different mean changes: -3.0 vs -0.6 and -2.9 vs -1.5 letters.)",
    ]),
    "Safety: reading-centre microvascular abnormalities at week 96 in 77/223 (35%) vs 13/109 (12%), involving the fovea in 22 (10%) vs 3 (3%); investigator-reported 10/276 (4%) vs 0. Cataract 10% vs 9%. Cardiac adverse events 14% vs 8%; arteriothrombotic events 3% vs 4%.",
    "Cost: about GBP 1,343 per patient for stereotactic RT; net saving GBP 565 (95% CI -1,483 to 332; p=0.21).",
    "Conclusion at 2 years: stereotactic RT reduced the ranibizumab burden without compromising vision; long-term safety and durability were unknown. See the year 3-4 report below, which reversed this conclusion.",
], read=[("open-access PDF (St George's, University of London)", "https://openaccess.sgul.ac.uk/id/eprint/118540/1/1-s2.0-S0140673624006871-main.pdf")],
   tags=["Randomised, double-masked, sham-controlled"])

STAR26 = E("STAR, year 3 and 4 extended follow-up (BMJ 2026)", "same trial: single 16 Gy stereotactic RT vs sham", [
    "411 patients (274 vs 137); year-4 analysis in 222 (81%) vs 106 (77%). After 2 years, patients returned to routine care with masking maintained.",
    "Jackson TL, Desai R, Wafa HA, Lee CN, Wang Y, Peacock JL, Peto T, Chakravarthy U, Zhu X, Dakin H, Wordsworth S, Clinch P, Ramazzotto L, Neffendorf JE, O'Sullivan JM, Reeves BC, et al.; STAR study group. Stereotactic radiotherapy for neovascular age related macular degeneration: year 3 and 4 extended follow up results of a randomised, double masked, sham controlled, device trial (STAR). BMJ 2026;393:e729694. "
    + doi("10.1136/bmj-2026-729694") + ". Published 18 June 2026.",
    ("Outcomes:", [
        "Anti-VEGF injections over 4 years 19.1 (SD 10.9) vs 21.6 (SD 11.3); adjusted difference -3.2 (95% CI -5.7 to -0.7). In years 3-4 alone, 8.4 vs 8.3: no further reduction after year 2.",
        "Visual acuity 8.3 letters worse after stereotactic RT than after sham (95% CI -12.7 to -4.0).",
        "Reading-centre microvascular abnormalities 126/218 (58%) vs 16/102 (16%). Other adverse events similar.",
    ]),
    "Authors' conclusion: the reduction in injections lasted to year 4, but the worse vision reverses the year-2 conclusions; the results \"no longer support the use of SRT to treat neovascular AMD\".",
], read=[("abstract (Nuffield Department of Population Health)", "https://www.ndph.ox.ac.uk/publications/publication_modal/2435221"),
         ("record (Oxford Research Archive)", "https://ora.ox.ac.uk/objects/uuid:91630e17-3fd7-4c51-a6a6-d1348cdba7e7")],
   tags=["Randomised, double-masked, sham-controlled", "Abstract only"])

INTREPID = E("INTREPID (multicentre), year 2", "stereotactic RT 16 Gy or 24 Gy vs sham, with anti-VEGF as needed", [
    "Randomised, double-masked, sham-controlled, multicentre phase II; 230 patients with neovascular AMD needing ongoing anti-VEGF (at least 3 injections in the previous year). Arms: 16 Gy, 24 Gy or sham; ranibizumab as needed in year 1, then bevacizumab or ranibizumab as needed.",
    "Jackson TL, Chakravarthy U, Slakter JS, Muldrew A, Shusterman EM, O'Shaughnessy D, Arnoldussen M, Gertner ME, Danielson L, Moshfeghi DM. Stereotactic radiotherapy for neovascular age-related macular degeneration: year 2 results of the INTREPID study. Ophthalmology 2015;122(1):138-145.",
    "Injections as needed in year 2: 4.5 after 16 Gy (p=0.008 vs sham), 5.4 after 24 Gy (p=0.09), 6.6 after sham.",
    "Mean visual acuity fell by about 10 letters (16 Gy), 7.5 (24 Gy) and 6.7 (sham); 68-79% per arm lost fewer than 15 letters.",
    "Microvascular abnormalities in 6 sham vs 29 irradiated eyes; 18 attributed to radiation, 2 possibly affecting vision (about 1%).",
    "Exploratory: the best response was in lesions that fitted the treatment zone and were actively leaking (lesions 4 mm or smaller, above-median macular volume); this shaped STAR's eligibility criteria. The year-1 paper (Ophthalmology 2013) was not read.",
], read=[("abstract (Queen's University Belfast)", "https://pure.qub.ac.uk/en/publications/stereotactic-radiotherapy-for-neovascular-age-related-macular-deg/")],
   tags=["Randomised phase II", "Abstract only"])

CABERNET = E("CABERNET", "epimacular brachytherapy plus ranibizumab vs ranibizumab alone, treatment-naive neovascular AMD", [
    "Randomised phase III trial, 494 treatment-naive patients, 2:1: vitrectomy with an epimacular Sr-90 beta source (dose not stated in the abstract read) plus 2 ranibizumab loading injections vs 3 ranibizumab loading injections then quarterly injections; retreatment as needed.",
    "Dugel PU, Bebchuk JD, Nau J, Reichel E, Singer M, Barak A, Binder S, Jackson TL. Epimacular brachytherapy for neovascular age-related macular degeneration: a randomized, controlled trial (CABERNET). Ophthalmology 2013;120(2):317-327. " + pm(23174399) + ".",
    "At 24 months: lost fewer than 15 letters 77% vs 90% (non-inferiority not shown with the 10% margin; met with a 20% margin). Gained 15 letters or more 16% vs 26%. Mean change in visual acuity -2.5 vs +4.4 letters. Injections 6.2 vs 10.4.",
    "At least one serious adverse event 54% (mostly cataract after vitrectomy) vs 18%. Mild non-proliferative radiation retinopathy 3%.",
    "Conclusion: the results do not support routine epimacular brachytherapy for treatment-naive neovascular AMD.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-23174399")], tags=["Randomised phase III", "Abstract only"])

MERLOT = E("MERLOT", "epimacular brachytherapy plus ranibizumab vs ranibizumab alone, previously treated neovascular AMD", [
    "Randomised phase III trial of patients already on ranibizumab: 363 enrolled according to the abstract, with 224 given vitrectomy plus 24 Gy epimacular brachytherapy and ranibizumab as needed vs 119 given ranibizumab as needed (the arm numbers sum to 343). 12 months of follow-up.",
    "Epimacular brachytherapy for previously treated neovascular age-related macular degeneration (MERLOT): a phase 3 randomized controlled trial. Ophthalmology 2016;123(6):1287-1296. " + doi("10.1016/j.ophtha.2016.02.028") + ", " + pm(27086023) + " (authors not shown on the page read).",
    "Injections as needed 4.8 vs 4.1 (p=0.068). Visual acuity -4.8 vs -0.9 letters (95% CI of the difference -6.6 to -1.8, favouring ranibizumab alone). Lost fewer than 15 letters 84% vs 92% (p=0.007). One radiation retinal vascular abnormality.",
    "Conclusion: epimacular brachytherapy is not supported for chronic active neovascular AMD.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/27086023/")], tags=["Randomised phase III", "Abstract only"])

COCHRANE_AMD = E("Cochrane review (Evans 2020)", "radiotherapy for neovascular age-related macular degeneration", [
    "Systematic review of 18 randomised trials (about 2,300-2,400 participants): 15 external beam (1 stereotactic) and 3 brachytherapy (plaque or epimacular); doses about 7.5-24 Gy; 4 trials compared RT plus anti-VEGF with anti-VEGF alone. Searches to May 2020, so STAR is not included.",
    "Evans JR, Igwe C, Jackson TL, Chong V. Radiotherapy for neovascular age-related macular degeneration. Cochrane Database Syst Rev 2020;8:CD004004. " + doi("10.1002/14651858.CD004004.pub4") + ".",
    "Loss of 3 or more lines at 12 months: RT vs sham or no RT, RR about 0.82 (95% CI about 0.64-1.04), low certainty. RT plus anti-VEGF vs anti-VEGF alone, RR about 2.11 (about 1.4-3.17), moderate certainty, driven by epimacular brachytherapy. Three of the four combination trials found fewer injections with RT (moderate certainty).",
    "Conclusion: it is uncertain whether RT works; most trials predate anti-VEGF treatment.",
], read=[("plain-language summary (Cochrane)", "https://www.cochrane.org/CD004004")],
   tags=["Cochrane systematic review", "Plain-language summary only; figures approximate"])


def amd():
    intro = ("<p>This is a NeoRO page, written in December 2026; the wikibook has no page on age-related macular degeneration. "
             "In neovascular (wet) AMD, abnormal vessels grow under the macula. Standard treatment is repeated intravitreal anti-VEGF injections; RT has been tested to reduce how many injections are needed. "
             "The guidance, randomised trials and Cochrane review on stereotactic RT and epimacular brachytherapy are below. For uveal melanoma, see " + OCMEL + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Stereotactic RT (STAR):</b> at 2 years, a single 16 Gy reduced ranibizumab injections by 22% with vision that met non-inferiority (Lancet 2024). At 4 years (BMJ, June 2026), injections were still reduced (adjusted difference -3.2), but visual acuity was 8.3 letters worse than after sham, and microvascular abnormalities were seen in 58% vs 16%. The authors now conclude that the results no longer support stereotactic RT for neovascular AMD.</li>
<li><b>Epimacular brachytherapy:</b> two phase III trials (CABERNET, MERLOT) found worse vision than with anti-VEGF alone and do not support its use.</li>
<li><b>Guidance:</b> NICE (2004 and 2011, unchanged when renumbered in 2026) restricts RT and epiretinal brachytherapy for AMD to research. The Cochrane review (2020) judged it uncertain whether RT works; it predates STAR.</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', NICE24, NICE279,
        '<h2 id="Stereotactic">Stereotactic radiotherapy</h2>',
        S("top", "Randomised trials", [STAR26, STAR24, INTREPID], intro="STAR is listed with its newest report first."),
        '<h2 id="Epimacular">Epimacular brachytherapy</h2>',
        S("top", "Randomised trials", [CABERNET, MERLOT]),
        '<h2 id="Systematic_review">Systematic review</h2>', S("top", "", [COCHRANE_AMD]),
        "<p>Other benign eye conditions on NeoRO: " + GRAVES + ", " + PTERYG + ", " + PSEUDO + ", " + HEMANG + " (choroidal haemangioma).</p>",
    ]
    write_page("Benign/Macular_degeneration", "Radiation Oncology/Benign/Macular degeneration",
               "New NeoRO page: neovascular AMD. STAR 2024 (2-year) and BMJ 2026 year 3-4 report (worse vision; authors no longer support SRT); INTREPID; CABERNET and MERLOT epimacular brachytherapy; Cochrane 2020; NICE HTG24 and HTG279",
               D, parts)


# ================================================================ 6. Sialorrhoea (new page)

AAN09 = G("top", "American Academy of Neurology 2009 practice parameter: ALS symptom management (sialorrhoea)", [
    ("Botulinum toxin B", "Should be considered for medically refractory sialorrhoea. Based on one Class I randomised trial (n=20): global improvement 82% vs 38% at 2-4 weeks, p&lt;0.05.", "Level B"),
    ("Low-dose RT to the salivary glands", "May be considered; \"possibly effective\". Based on two Class III studies (Harriman 2001; Andersen 2001, a single bilateral 7-7.5 Gy).", "Level C"),
], "From: Miller RG, Jackson CE, Kasarskis EJ, et al. Practice Parameter update: the care of the patient with amyotrophic lateral sclerosis: multidisciplinary care, symptom management, and cognitive/behavioral impairment (an evidence-based review). Neurology 2009;73(15):1227-1233 ("
   + doi("10.1212/WNL.0b013e3181bc01a4") + ", " + pm(19822873) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC2764728", "full text (PMC)") + ".")

EFNS12 = G("top", "EFNS 2012 guideline: clinical management of ALS (sialorrhoea)", [
    ("Salivary gland RT", "\"Irradiation of the salivary glands may be tried when pharmacological treatment fails.\" Based on Class IV evidence (four studies with satisfactory results).", "Good Clinical Practice Point"),
    ("Botulinum toxin", "Botulinum toxin B Level B; botulinum toxin A Level C.", ""),
], "From: EFNS Task Force (Andersen PM, et al.). EFNS guidelines on the clinical management of amyotrophic lateral sclerosis (MALS) - revised report of an EFNS task force. Eur J Neurol 2012;19(3):360-375 ("
   + pm(21914052) + "; citation details taken from search results). Read at: " + a("https://scispace.com/pdf/efns-guidelines-on-the-clinical-management-of-amyotrophic-23ryvnse4m.pdf", "full text (SciSpace)") + ".")

NICE42 = G("top", "NICE NG42: motor neurone disease (sialorrhoea)", [
    ("Recommendations 1.8.10-1.8.15", "Antimuscarinic drugs first line; glycopyrronium if there is cognitive impairment; botulinum toxin A first or second line. Radiotherapy is not mentioned.", ""),
], "From: National Institute for Health and Care Excellence. Motor neurone disease: assessment and management (NG42; 2016, updated 2019, minor changes 2022 and 2024). Read at: "
   + a("https://nice.org.uk/guidance/ng42/resources/motor-neurone-disease-assessment-and-management-1837449470149", "NICE guidance (PDF)") + ". Summarised in NeoRO's words.")

STEEN = E("Groningen (Steenbakkers 2022)", "parotid RT vs submandibular RT vs sham for drooling in parkinsonism", [
    "Single-centre randomised, double-blind, sham-controlled trial (phase not stated); 31 patients with parkinsonism and drooling (UPDRS item 6 of 3 or more): sham 10, parotid RT 11, submandibular RT 10. 12 Gy in 2 fractions of 6 Gy one week apart (10-14 MeV electrons; 2 submandibular patients had 6 MV photons). Sham patients crossed over to active RT at 6 months.",
    "Steenbakkers RJHM, van Doornik SP, Vissink A, Kerdijk W, van Laar T. Radiation of parotid or submandibular glands is effective for drooling in patients with parkinsonism; a randomised double-blind placebo-controlled trial. Clin Park Relat Disord 2022;6:100138. "
    + doi("10.1016/j.prdoa.2022.100138") + ", " + pm(35243319) + ".",
    ("Primary outcome (patient-rated UPDRS item 6):", [
        "Parotid RT vs sham: significant at 1 month (p&lt;0.001), 3 months (p=0.001) and 6 months (p&lt;0.001).",
        "Submandibular RT vs sham: p=0.183 (1 month), 0.084 (3 months), 0.011 (6 months).",
        "Parotid vs submandibular: not significant (p=0.250 at 6 months; 0.689 at 12 months). Arm means are given only in a figure.",
    ]),
    "Stimulated salivary flow fell in both RT arms, and the effect lasted to 12 months.",
    "Adverse events were mostly transient (dry mouth, sticky saliva, swallowing problems, mucositis, loss of taste, gland pain or swelling) and improved by 3 months; sticky saliva 33% after submandibular vs 13% after parotid RT.",
    "Conclusion: salivary gland RT is effective with few adverse events; the authors prefer parotid RT because of fewer side effects.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8861815")], tags=["Small randomised trial", "Phase not stated"])

HAWKEY = E("Hawkey 2016 systematic review", "radiotherapy for sialorrhoea", [
    "Systematic review of 10 studies (4 prospective, 6 retrospective; 1998-2014), 216 patients with Parkinson's disease or ALS treated with external beam RT (electrons or photons).",
    "Hawkey NM, Zaorsky NG, Galloway TJ. The role of radiation therapy in the management of sialorrhea: a systematic review. Laryngoscope 2016;126(1) (January 2016; pages not shown on the page read). " + pm(26152655) + ".",
    "Symptomatic improvement 176/216 (81%). Short-term toxicity 86/216 (40%); long-term toxicity 24/207 (12%). The most common field covered both submandibular glands and the lower two-thirds of the parotids.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/26152655/the-role-of-radiation-therapy-in-the-management-of-sialorrhea-a-systematic-review")],
   tags=["Systematic review of non-randomised studies", "Abstract only"])

JCND = E("J Clin Neuromuscul Dis 2020 systematic review", "radiotherapy and botulinum toxin for sialorrhoea in ALS", [
    "Systematic review, search to March 2017. RT: 10 studies, 171 patients; most improved, with mild adverse events.",
    "The role of radiation therapy and botulinum toxin injections in the management of sialorrhea in patients with amyotrophic lateral sclerosis: a systematic review. J Clin Neuromuscul Dis 2020;21(4):205-221. " + doi("10.1097/CND.0000000000000273") + ", " + pm(32453096) + " (authors not shown on the page read).",
    "Conclusion: RT and botulinum toxin are both effective when medical management fails; RT may give longer-lasting improvement with fewer complications.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/32453096/")], tags=["Systematic review of non-randomised studies", "Abstract only"])

COCHRANE_SIAL = E("Cochrane review (motor neurone disease, sialorrhoea)", "treatment for sialorrhoea in ALS/MND", [
    "Found only one randomised trial (botulinum toxin B, n=20) and no randomised trial of RT. Cochrane Database Syst Rev CD006981.pub2 " + doi("10.1002/14651858.CD006981.pub2") + " (authors and year not shown on the page read).",
], read=[("Cochrane Library", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD006981.pub2")], tags=["Cochrane systematic review"])


def sialorrhoea():
    intro = ("<p>This is a NeoRO page, written in December 2026; the wikibook has no page on sialorrhoea. "
             "Sialorrhoea (drooling) is common in motor neurone disease (ALS) and Parkinson's disease. When drugs and botulinum toxin fail or are unsuitable, low-dose RT to the salivary glands has been used. "
             "The guidelines, one small randomised trial and the systematic reviews are below. Salivary gland cancer is on " + SALIV + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Guidelines:</b> in ALS, the American Academy of Neurology (2009) says salivary gland RT may be considered (Level C) and EFNS (2012) says it may be tried when drugs fail (good clinical practice point). NICE NG42 (motor neurone disease) recommends antimuscarinics and botulinum toxin A and does not mention RT.</li>
<li><b>Randomised evidence:</b> one small double-blind trial in parkinsonism (31 patients, 12 Gy in 2 fractions) found parotid RT better than sham at 1, 3 and 6 months, with mostly transient side effects. The Cochrane review in motor neurone disease found no RT trial.</li>
<li><b>Systematic reviews of non-randomised studies:</b> symptom improvement in 81% (216 patients), short-term toxicity in 40% and long-term toxicity in 12%.</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>', AAN09, EFNS12, NICE42,
        '<h2 id="Randomized">Randomised trial</h2>', S("top", "", [STEEN]),
        '<h2 id="Systematic_reviews">Systematic reviews</h2>', S("top", "", [HAWKEY, JCND, COCHRANE_SIAL]),
    ]
    write_page("Benign/Sialorrhoea", "Radiation Oncology/Benign/Sialorrhoea",
               "New NeoRO page: sialorrhoea. AAN 2009 (Level C), EFNS 2012 (good clinical practice point), NICE NG42 (RT not mentioned); Steenbakkers 2022 sham-controlled RCT in parkinsonism; Hawkey 2016 and JCND 2020 systematic reviews; Cochrane (no RT trials)",
               D, parts)


# ================================================================ 7. Haemangioma (new page)

DEGRO22_VH = G("top", "DEGRO S2e guideline v3.0 (2022): vertebral haemangioma", [
    ("Dose", "2 Gy per fraction to 34-36 Gy.", "Evidence level 2c, grade B"),
    ("Grading", "Oxford CEBM levels; grade B means RT \"should be carried out\".", ""),
], "From: German Society for Radiation Oncology (DEGRO), specialist group Radiotherapy of Benign Diseases. S2e guideline \"Strahlentherapie gutartiger Erkrankungen\", version 3.0, 30 November 2022 (English translation 2024), summary table (Tabelle 20). Read at: "
   + a("https://www.degro.org/gutartige-erkrankungen/wp-content/uploads/sites/14/2023/10/Leitlinie-20221130-Tabelle.pdf", "summary table (DEGRO)") + "; "
   + a("https://degro.org/wp-content/uploads/2024/10/S2e-Guideline-Radiotherapy-of-Benign-Diseases-Ready-Final-Version-Englisch-USA.pdf", "English guideline (DEGRO; the haemangioma section itself was not read)") + ".")

GCGBD_VH = G("top", "German Cooperative Group on Benign Diseases (DEGRO) 2015 evidence summary: symptomatic vertebral haemangioma", [
    ("Evidence", "66 studies, 548 patients. Pooled retrospective data (464 cases, 65 series): complete pain relief 57.6%, partial 27.7%, none 14.7% (overall 85.3%).", "Highest level of evidence 2c (prospective cohort)"),
    ("Recommendation", "Grade B (\"shall\" in the 2015 grading).", "Grade B"),
    ("Dose", "1.8-2.0 Gy, 5 fractions a week, to 34-36 Gy; pain relief and control were better above 34 Gy (and with 36 Gy or more).", ""),
], "From: Seegenschmiedt MH, Micke O, Muecke R; GCG-BD. Radiotherapy for non-malignant disorders: state of the art and update of the evidence-based practice guidelines. Br J Radiol 2015;88(1051):20150080 ("
   + doi("10.1259/bjr.20150080") + ", " + pm(25955230) + "). Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC4628533", "full text (PMC)")
   + ". The UK Royal College of Radiologists removed its vertebral haemangioma chapter from the 2023 edition of its benign disease recommendations.")

HEYD = E("German multicentre study (Heyd 2010)", "conventional RT for symptomatic vertebral haemangioma", [
    "Retrospective, 7 German centres, 1969-2008: 84 patients, 96 lesions; median 34 Gy in 2 Gy fractions. Median follow-up 68 months.",
    "Heyd R, Seegenschmiedt MH, Rades D, Winkler C, Eich HT, Bruns F, Gosheger G, Willich N, Micke O. Radiotherapy for symptomatic vertebral hemangiomas: results of a multicenter study and literature review. Int J Radiat Oncol Biol Phys 2010 (1 May). " + pm(19699592) + ".",
    "Overall response 90.5% (complete 61.9%, partial 28.6%, none 9.5%); reossification 26.2%. 34 Gy or more was significantly better than less than 34 Gy.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/19699592")], tags=["Retrospective (not level 1)", "Abstract only"])

CONTI = E("Conti 2022 systematic review and meta-analysis", "radiosurgery for benign vertebral body haemangioma", [
    "3 series, 23 patients, 24 lesions; radiosurgery or SBRT 13-35 Gy in 1-5 fractions; follow-up 7.3-84 months.",
    "Conti A, Starnoni D, Barges-Coll J, Papadimitriou K, Levivier M, Tuleasca C. Radiosurgery for benign vertebral body hemangiomas of the spine: a systematic review and meta-analysis. World Neurosurg 2022;164:97-105. "
    + doi("10.1016/j.wneu.2022.03.120") + ", " + pm(35378316) + ".",
    "Complete response 45.7%, partial 23.6%, stable 37.2%; overall response 94.1%; pain relief 87.5%; no progression.",
    "Tissue damage 22.3% (6/21, from one high-dose series; the figures are internally inconsistent in the paper).",
], read=[("full text (University of Bologna)", "https://cris.unibo.it/retrieve/094d2605-b63d-47b1-a544-2774b03f7294/1-s2.0-S1878875022004144-main.pdf"),
         ("abstract (University of Bologna)", "https://cris.unibo.it/handle/11585/903259")],
   tags=["Meta-analysis of case series"])

SWAIFY = E("Swaify 2024", "ruthenium-106 plaque brachytherapy for choroidal haemangioma", [
    "Case series of 7 patients treated with Ru-106, 50 Gy. Swaify IY, et al. Ocul Oncol Pathol 2024;10(3):146-153.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11368397")], tags=["Case series (not level 1)"])


def hemangioma():
    intro = ("<p>This is a NeoRO page, written in December 2026; the wikibook's " + BENIGN + " index lists haemangioma, but the wikibook has no page on it. "
             "Haemangiomas are benign vascular tumours. RT is mainly used for painful or growing vertebral haemangiomas; choroidal haemangiomas are sometimes treated with plaque brachytherapy. "
             "No randomised trial exists for either. See also " + SPINE_SRS + " and " + OCMEL + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Vertebral haemangioma:</b> the German DEGRO guideline (2022) recommends 34-36 Gy in 2 Gy fractions (evidence level 2c, grade B). The evidence is retrospective: pooled series report pain relief in about 85%, and a German multicentre series found 34 Gy or more better than lower doses. A small meta-analysis of radiosurgery (23 patients) reports an overall response of 94.1%.</li>
<li><b>Choroidal haemangioma:</b> NeoRO found no guideline and only small case series.</li>
<li><b>Infantile and other haemangiomas</b> were not searched; no evidence is given here.</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Vertebral">Vertebral haemangioma</h2>',
        '<h3 id="Vertebral_guidelines">Guidelines</h3>', DEGRO22_VH, GCGBD_VH,
        '<h3 id="Vertebral_evidence">Evidence</h3>',
        S("top", "Meta-analysis and multicentre series", [CONTI, HEYD], intro="No randomised trial exists."),
        '<h2 id="Choroidal">Choroidal haemangioma</h2>',
        "<p>No guideline recommendation on RT for choroidal haemangioma was found in December 2026.</p>",
        S("top", "", [SWAIFY], intro="Context only."),
        "<p>Other benign eye conditions on NeoRO: " + GRAVES + ", " + PTERYG + ", " + PSEUDO + ", " + AMD + ".</p>",
    ]
    write_page("Benign/Hemangioma", "Radiation Oncology/Benign/Hemangioma",
               "New NeoRO page: haemangioma. Vertebral: DEGRO S2e 2022 (34-36 Gy, EL 2c, grade B) and GCG-BD 2015 summary, Heyd 2010 multicentre series, Conti 2022 radiosurgery meta-analysis; choroidal: case series only",
               D, parts)


if __name__ == "__main__":
    graves()
    vbt()
    pterygium()
    pseudotumor()
    amd()
    sialorrhoea()
    hemangioma()
