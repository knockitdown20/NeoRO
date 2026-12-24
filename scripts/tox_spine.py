"""Toxicity/Spine (spinal cord tolerance, radiation myelopathy): December 2026 update boxes.

Source notes: /home/claude/notes/cns_spine.md (research session December 2026). Every figure is copied from
those notes; figures the notes mark NOT READ (e.g. the QUANTEC summary-table "6% at 60 Gy") are left out.
Defines pages() for scripts/gen_toxicity.py.
"""
from neoro_lib import E, S, G, HTML, a, pm, doi, wiki, tag
from tox_common import PL, GR, refs

P = "Toxicity/Spine"
SRS = wiki("Spinal_radiosurgery", "Spinal radiosurgery")
MSCC = wiki("Palliation/Spinal_Cord_Compression/Randomized", "Spinal cord compression: randomized evidence")
BONE = wiki("Palliation/Bone_metastases", "Bone metastases")


def _cite(text, links):
    """Citation text followed by its links (if any) and a full stop."""
    return text + (" " + links if links else "") + "."


# ---------------------------------------------------------------- after:Fractionated (pooled tolerance)
def _quantec():
    return E("QUANTEC (Kirkpatrick 2010)", "dose-volume effects in the spinal cord", [
        "Pooled review of human dose-volume data on myelopathy, with preclinical data.",
        _cite("Kirkpatrick JP, van der Kogel AJ, Schultheiss TE. Radiation dose-volume effects in the spinal cord. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S42-9.",
              PL("Radiation dose-volume effects in the spinal cord", "Kirkpatrick", 2010, pmid=20171517, doi="10.1016/j.ijrobp.2009.04.095")),
        "Conventional fractionation (1.8-2 Gy per fraction, full-thickness cord): estimated myelopathy risk under 1% at 54 Gy and under 10% at 61 Gy; risk depends strongly on dose per fraction. Alpha/beta 0.87 Gy.",
        "Re-irradiation (animal and human data): partial repair of occult injury becomes apparent about 6 months after RT and increases over the next 2 years.",
        "Radiosurgery: myelopathy is rare (under 1%) when the maximum cord dose is limited to the equivalent of 13 Gy in 1 fraction or 20 Gy in 3 fractions.",
        "Conclusion: tolerance under conventional fractionation is well defined, but long-term data are insufficient to define a dose-volume relationship for partial-cord irradiation with hypofractionation. The often-quoted QUANTEC summary-table figures could not be read (full text not open), so only the abstract figures are given here.",
    ], read=[("abstract (PubMed)", "https://www.pubmed.gov/20171517/"),
             ("abstract (Europe PMC record)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22radiation%20dose-volume%20effects%20in%20the%20spinal%20cord%22&format=json&resultType=core")],
       tags=["Pooled review", "Read in abstract only"])


def _schultheiss():
    return E("Schultheiss 2008 (USA)", "dose-response of the human cervical spinal cord (basis of the QUANTEC conventional figures)", [
        "Pooled analysis: 8 data points for cervical myelopathy from 5 published reports, fitted to a dose-response model.",
        _cite("Schultheiss TE. The radiation dose-response of the human spinal cord. Int J Radiat Oncol Biol Phys 2008;71(5):1455-9 (page numbers not verified)",
              PL("The radiation dose-response of the human spinal cord", "Schultheiss", 2008)),
        "Median tolerance dose (D50) for the cervical cord 69.4 Gy (95% CI 66.4-72.6); alpha/beta 0.87 Gy. Extrapolated myelopathy probability 0.03% at 45 Gy and 0.2% at 50 Gy; dose for a 5% rate 59.3 Gy.",
        "Conclusion: the estimates apply to doses per fraction under 2 Gy.",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/21124401")], tags=["Read in abstract only"])


def _pentec():
    return E("PENTEC (Cooper 2024, USA)", "radiation myelopathy in children with cancer", [
        "Pooled systematic review: 1,329 reports screened, 144 reviewed; 16 reports with 33 cases of radiation myelitis.",
        _cite("Cooper BT, Mayo CS, Milano MT, et al. Int J Radiat Oncol Biol Phys 2024;119(2):494-506.",
              PL("Predictive factors associated with radiation myelopathy in pediatric patients with cancer: a PENTEC comprehensive review", "Cooper", 2024, pmid=38323945)),
        "Median age 13 years (0.2-18); mainly rhabdomyosarcoma (9), medulloblastoma (5) and Hodgkin lymphoma (2). Chemotherapy included vincristine (15), intrathecal methotrexate (12) and intrathecal cytarabine (10).",
        "Median RT dose 40 Gy (24-57.4) at a median 1.8 Gy per fraction (1.3-2.6). Mean dose in cases given chemotherapy 39.6 Gy vs 49.7 Gy without (P=.04). Median latency 7 months (1-29); higher dose went with longer latency (P=.03). Recovery in 2 of 17 with adequate follow-up; fatal in 6 of 15 evaluable.",
        "No dose constraints: events were too rare for NTCP modelling.",
        "Conclusion: myelopathy occurred at lower doses in children given chemotherapy.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/fiocruz/resource/pt/mdl-38323945")],
       tags=["Pooled review", "Read in abstract only"])


# ---------------------------------------------------------------- after:Fractionated (palliative RCTs)
def _scorad():
    return E("SCORAD III (UK and Australia)", "8 Gy in 1 fraction vs 20 Gy in 5 fractions for metastatic spinal cord compression", [
        "Randomised phase III; 686 eligible (345 vs 341). Median follow-up 13.3 weeks.",
        _cite("Hoskin PJ, Hopkins K, Misra V, et al. JAMA 2019;322(21):2084-2094.",
              PL("Effect of single-fraction vs multifraction radiotherapy on ambulatory status among patients with spinal canal compression from metastatic cancer: the SCORAD randomized clinical trial", "Hoskin", 2019, pmid=31794625, doi="10.1001/jama.2019.17913")),
        "Toxicity: grade 3-4 adverse events 20.6% vs 20.5%. The article does not mention radiation myelopathy or neurological toxicity.",
        "Main results: " + MSCC + ".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6902166")])


def _icorg():
    return E("ICORG 05-03 (Ireland)", "10 Gy in 1 fraction vs 20 Gy in 5 fractions for metastatic spinal cord compression", [
        "Randomised phase III; 117 randomised (58 single fraction, 59 five fractions). Median follow-up 5.6 months.",
        _cite("Thirion PG, Dunne MT, Kelly PJ, et al. Br J Cancer 2020;122:1315-1323.",
              PL("Non-inferiority randomised phase 3 trial comparing two radiation schedules (single vs. five fractions) in malignant spinal cord compression", "Thirion", 2020, doi="10.1038/s41416-020-0768-z")),
        "Toxicity: one grade 3 late event (pain, upper thigh or hip) in the 20 Gy arm; no higher-grade toxicity in the single-fraction arm. The discussion states that radiation myelopathy was not seen after re-treatment.",
        "Main results: " + MSCC + ".",
    ], read=[("full text (Nature)", "https://www.nature.com/articles/s41416-020-0768-z.pdf")])


def _maranzano05():
    return E("Maranzano 2005 (Italy)", "8 Gy x 2 vs split course (5 Gy x 3 then 3 Gy x 5) for metastatic spinal cord compression", [
        "Randomised phase III; 300 randomised, 276 assessable. Median follow-up 33 months (4-61).",
        _cite("Maranzano E, Bellavita R, Rossi R, et al. J Clin Oncol 2005;23(15):3358-3365.",
              PL("Short-course versus split-course radiotherapy in metastatic spinal cord compression: results of a phase III, randomized, multicenter trial", "Maranzano", 2005, pmid=15738534, doi="10.1200/JCO.2005.08.193")),
        "Toxicity: \"Late toxicity was never recorded.\" Myelopathy is not mentioned in the abstract.",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/15738534/")], tags=["Read in abstract only"])


def _maranzano09():
    return E("Maranzano 2009 (Italy)", "8 Gy x 1 vs 8 Gy x 2 for metastatic spinal cord compression", [
        "Randomised phase III, multicentre; 327 randomised, 303 assessable (150 vs 153). Median follow-up 31 months (4-58).",
        _cite("Maranzano E, et al. Radiother Oncol 2009;93:174-179 (co-authors and DOI not seen)",
              PL("8 Gy single-dose radiotherapy is effective in metastatic spinal cord compression: results of a phase III randomized multicentre Italian trial", "Maranzano", 2009)),
        "Toxicity: light acute toxicity in a minority; late toxicity was never recorded. Myelopathy is not mentioned in the abstract.",
        "Main results: " + MSCC + ".",
    ], read=[("abstract (AMiner)", "https://aminer.org/pub/53e9a758b7602d9703093a58/gy-single-dose-radiotherapy-is-effective-in-metastatic-spinal-cord-compression-results")],
       tags=["Read in abstract only"])


def _score2():
    return E("SCORE-2 (ARO 2009/01, Germany and Europe)", "4 Gy x 5 vs 3 Gy x 10 for metastatic epidural spinal cord compression", [
        "Randomised phase III.",
        _cite("Rades D, Šegedin B, Conde-Moreno AJ, et al. J Clin Oncol 2016;34(6):597-602.",
              PL("Radiotherapy with 4 Gy x 5 versus 3 Gy x 10 for metastatic epidural spinal cord compression", "Rades", 2016)),
        "The abstract makes no statement on toxicity or myelopathy; the full text was not read.",
    ], read=[("abstract (University of Lübeck)", "https://research.uni-luebeck.de/en/publications/radiotherapy-with-4-gy-5-versus-3-gy-10-for-metastatic-epidural-s/")],
       tags=["Read in abstract only"])


def _sc20():
    return E("NCIC CTG SC.20 (international)", "8 Gy in 1 fraction vs 20 Gy in multiple fractions for re-irradiation of painful bone metastases", [
        "Randomised; 425 vs 425.",
        _cite("Chow E, van der Linden YM, Roos D, et al. Lancet Oncol 2014;15(2):164-171.",
              PL("Single versus multiple fractions of repeat radiation for painful bone metastases", "Chow", 2014, doi="10.1016/S1470-2045(13)70556-4")),
        "Toxicity: spinal cord or cauda equina compression 7/425 (2%) vs 2/425 (under 1%), OR 3.54 (0.73-17.15), p=0.094; pathological fractures 7% vs 5%. Myelopathy is not reported in the abstract; the full text was not read.",
        "Main results: " + BONE + ".",
    ], read=[("abstract (McMaster Experts)", "https://experts.mcmaster.ca/scholarly-works/1503134")], tags=["Read in abstract only"])


def _dosis():
    return E("DOSIS (Switzerland, Belgium, Germany, Italy, Poland)", "dose-intensified SBRT vs conventional RT for painful vertebral metastases", [
        "Randomised phase III, 15 centres, stopped early; 63 randomised 1:1. SBRT 48.5 Gy in 10 fractions (epidural involvement) or 40 Gy in 5 fractions (no epidural involvement) to the high-dose PTV (33 patients, 36 metastases) vs conventional 30 Gy in 10 or 20 Gy in 5 fractions (30 patients, 31 metastases).",
        _cite("Guckenberger M, Billiet C, Schnell D, et al. Cancer 2024;130(15):2713-2722.",
              PL("Dose-intensified stereotactic body radiotherapy for painful vertebral metastases: a randomized phase 3 trial", "Guckenberger", 2024, pmid=38581694, doi="10.1002/cncr.35310")),
        "Median follow-up 10 months (IQR 5-15).",
        "Toxicity: no radiation myelopathy and no plexopathy in either arm; vertebral compression fracture 19.4% vs 13.3% (p=.47); no grade 4-5 treatment-related adverse events; adverse events did not differ between arms (detailed tables are in the supplement, not read). The paper does not state the cord constraint.",
        "Pain response at 6 months (primary endpoint, for context) 69.4% vs 41.9% (p=.02). Main results: " + SRS + ".",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/38581694/"),
             ("full text (Università di Modena)", "https://iris.unimo.it/retrieve/e691064b-b9df-413d-ac1e-8345ad896ee0/DOSISTrial_Madani_CAncer_2024.pdf")])


# ---------------------------------------------------------------- after:Single_fraction (SBRT tolerance)
def _hytec():
    return E("HyTEC (Sahgal 2021, AAPM working group)", "spinal cord dose tolerance to SBRT, de novo and re-irradiation", [
        "Pooled NTCP review. De novo: 9 myelopathy cases from the literature with 66 controls (the Sahgal 2013 data set), modelled by maximum likelihood with bootstrap confidence intervals, compared with the Katsoulakis-Gibbs logistic model (3 myelopathy events in 278 treatments). Re-irradiation: the Sahgal 2012 data set (see Re-irradiation tolerance below).",
        _cite("Sahgal A, Chang JH, Ma L, et al. Spinal cord dose tolerance to stereotactic body radiation therapy. Int J Radiat Oncol Biol Phys 2021;110(1):124-136 (online 10 October 2019).",
              PL("Spinal cord dose tolerance to stereotactic body radiation therapy", "Sahgal", 2021, pmid=31606528, doi="10.1016/j.ijrobp.2019.09.038")),
        "De novo SBRT, spinal cord point maximum dose going with a 1-5% myelopathy risk: 1 fraction 12.4-14.0 Gy (12.4 Gy with the thecal sac as surrogate, Sahgal model, risk 5% or less; 14 Gy for the myelogram-defined cord, Katsoulakis-Gibbs model, risk about 1%, 95% CI 0.5%-1.8%); 2 fractions 17.0 Gy; 3 fractions 20.3 Gy; 4 fractions 23.0 Gy; 5 fractions 25.3 Gy. For 2-5 fractions the two models put the risk at 1% and 5% respectively.",
        "The paper also gives linear-quadratic conversions of 14 Gy (alpha/beta 2 Gy) of 19.3, 23.1, 26.2 and 28.8 Gy for 2-5 fractions, but states that these are not based on clinical data and cannot be recommended for practice. (The ESTRO 2024 guideline quotes the HyTEC limits as ranges that include these conversions.)",
        "Pain flare and vertebral compression fracture were outside the scope of the report.",
        "Conclusion: these limits correspond to a 1-5% myelopathy risk; larger studies with complete institutional cohorts are needed to refine them.",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/31606528/"),
             ("full text (AAPM)", "https://www.aapm.org/pubs/protected_files/HyTEC/HyTEC_21_NTCP_SpinalCord.pdf")],
       tags=["Pooled review"])


def _quantec_srs():
    return E("QUANTEC (Kirkpatrick 2010)", "spinal cord tolerance to radiosurgery", [
        "Myelopathy is rare (under 1%) when the maximum cord dose is limited to the equivalent of 13 Gy in 1 fraction or 20 Gy in 3 fractions; long-term data were insufficient to define a dose-volume relationship for hypofractionated partial-cord irradiation. "
        + PL("Radiation dose-volume effects in the spinal cord", "Kirkpatrick", 2010, pmid=20171517, doi="10.1016/j.ijrobp.2009.04.095")
        + ". Conventional figures under Fractionated below.",
    ], read=[("abstract (PubMed)", "https://www.pubmed.gov/20171517/")], tags=["Pooled review", "Read in abstract only"])


def _sahgal13():
    return E("Sahgal 2013 (international, multi-institutional)", "probabilities of radiation myelopathy specific to SBRT", [
        "Pooled case-control analysis: 9 patients with myelopathy after spine SBRT vs 66 spine SBRT patients without. Thecal sac dose-volume analysis (point maximum, 0.1-1 cc in 0.1 cc steps, 2 cc) converted to BED with alpha/beta 2 Gy; logistic regression.",
        _cite("Sahgal A, Weinberg V, Ma L, et al. Probabilities of radiation myelopathy specific to stereotactic body radiation therapy to guide safe practice. Int J Radiat Oncol Biol Phys 2013;85(2):341-347.",
              PL("Probabilities of radiation myelopathy specific to stereotactic body radiation therapy to guide safe practice", "Sahgal", 2013, pmid=22713832)),
        "The myelopathy and no-myelopathy groups differed significantly up to the 0.8 cc volume; the logistic fit at the point maximum had an AUC of 0.87.",
        "Thecal sac point maximum limits for a myelopathy risk of 5% or less: 12.4 Gy (1 fraction), 17.0 Gy (2), 20.3 Gy (3), 23.0 Gy (4), 25.3 Gy (5).",
        "Conclusion: these limits keep the risk at 5% or less and can guide safe practice. HyTEC 2021 (above) builds on this data set.",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/22713832")], tags=["Pooled review", "Read in abstract only"])


# ---------------------------------------------------------------- after:Single_fraction (SBRT RCTs)
def _sc24():
    return E("CCTG SC.24 / TROG 17.06 (Canada and Australia)", "SBRT 24 Gy in 2 fractions vs conventional 20 Gy in 5 fractions for painful spinal metastases", [
        "Randomised, open-label phase II/III, 13 Canadian and 5 Australian hospitals; 229 randomised (114 SBRT, 115 conventional). NCT02512965.",
        _cite("Sahgal A, Myrehaug SD, Siva S, et al. Stereotactic body radiotherapy versus conventional external beam radiotherapy in patients with painful spinal metastases: an open-label, multicentre, randomised, controlled, phase 2/3 trial. Lancet Oncol 2021;22(7):1023-1033.",
              PL("Stereotactic body radiotherapy versus conventional external beam radiotherapy in patients with painful spinal metastases: an open-label, multicentre, randomised, controlled, phase 2/3 trial", "Sahgal", 2021, doi="10.1016/S1470-2045(21)00196-0")),
        "Median follow-up 6.7 months (IQR 6.3-6.9), short for a late effect such as myelopathy.",
        "Toxicity: no radiation myelopathy in either arm. New or progressive vertebral compression fracture 12/110 (11%) vs 20/115 (17%); 30 of the 32 fractures were grade 1, with one grade 3 (SBRT) and one grade 4 (conventional). Pain flare at 1 month (post hoc) 45 (43%) vs 35 (34%). Grade 3 pain 5/110 (5%) vs 5/115 (4%); other grade 3 events were single cases; no treatment-related deaths.",
        "Conclusion: SBRT improved complete pain response at 3 months (35% vs 14%; RR 1.33 (1.14-1.55)) without excess toxicity. Main results: " + SRS + ".",
    ], read=[("full text (University of Toronto)", "https://surgery.utoronto.ca/sites/default/files/assets/news/documents/ATT_1623469388688_1-s2.0-S1470204521001960-main%281%29.pdf")])


def _rtog0631():
    return E("NRG Oncology/RTOG 0631 (USA and Canada)", "radiosurgery 16-18 Gy in 1 fraction vs conventional 8 Gy in 1 fraction for localised spine metastases", [
        "Randomised phase III, 2:1; 353 enrolled, 209 radiosurgery and 130 conventional analysed. Radiosurgery 16 Gy (55%) or 18 Gy (45%); conventional RT to the involved vertebra plus one above and one below. Protocol cord constraint: 10 Gy to 10% of the partial cord (5-6 mm above to 5-6 mm below the target) or 10 Gy to 0.35 cc of cord.",
        _cite("Ryu S, Deshmukh S, Timmerman RD, et al. Stereotactic radiosurgery vs conventional radiotherapy for localized vertebral metastases of the spine: phase 3 results of NRG Oncology/RTOG 0631 randomized clinical trial. JAMA Oncol 2023;9(6):800-807.",
              PL("Stereotactic radiosurgery vs conventional radiotherapy for localized vertebral metastases of the spine: phase 3 results of NRG Oncology/RTOG 0631 randomized clinical trial", "Ryu", 2023, pmid=37079324, doi="10.1001/jamaoncol.2023.0356")),
        "Outcomes to 24 months (median follow-up not reported).",
        "Toxicity: no clinical acute or late spinal cord complications were reported. MRI spinal cord signal change at 24 months 3.6% vs 1.7% (P=.38). Vertebral compression fracture at 24 months 19.5% vs 21.6% (P=.59). Any-grade acute adverse events within 3 months 7.7% vs 7.7%; late effects 5.6% vs 3.4% (P=.38); 3 grade 4 late events (2 radiosurgery, 1 conventional) attributed to sepsis or lymphopenia.",
        "Conclusion: radiosurgery was not superior for pain response at 3 months (41.3% vs 60.5%), and no spinal cord toxicity was seen; the authors report no clinical or radiographic cord toxicity alongside the MRI signal-change figures above. Main results: " + SRS + ".",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10119775/")])


def _sprave():
    return E("Heidelberg (Sprave 2018, Germany)", "single-fraction SBRT 24 Gy vs 3D conformal RT 30 Gy in 10 fractions for painful spinal metastases", [
        "Randomised exploratory phase II; 55 patients, 1:1. NCT02358720.",
        _cite("Sprave T, Verma V, Förster R, et al. Randomized phase II trial evaluating pain response in patients with spinal metastases following stereotactic body radiotherapy versus three-dimensional conformal radiotherapy. Radiother Oncol 2018;128(2):274-282.",
              PL("Randomized phase II trial evaluating pain response in patients with spinal metastases following stereotactic body radiotherapy versus three-dimensional conformal radiotherapy", "Sprave", 2018, doi="10.1016/j.radonc.2018.04.030")),
        "Primary endpoint (pain relief of more than 2 VAS points at 3 months) not different (p=0.13).",
        "Toxicity: no grade 3 or higher toxicity in the SBRT arm (CTCAE v4.03). Myelopathy is not mentioned in the abstract. Vertebral compression fracture 27.8% vs 5.0%, as given in the Wong 2023 meta-analysis (not read in the paper itself). Main results: " + SRS + ".",
    ], read=[("abstract (British Library)", "https://eld.bl.uk/catalog/100096664760_0x000001")],
       tags=["Randomised phase II", "Read in abstract only"])


def _wong():
    return E("Wong 2023 (international)", "SBRT vs conventional RT for spinal metastases: meta-analysis of randomised trials", [
        "Systematic review and meta-analysis of 3 RCTs (Sprave 2018, Sahgal 2021, Ryu 2023), 642 patients.",
        _cite("Wong HCY, Lee SF, Chan AW, et al. Radiother Oncol 2023;189:109914.",
              PL("Stereotactic body radiation therapy versus conventional external beam radiotherapy for spinal metastases: a systematic review and meta-analysis of randomized controlled trials", "Wong", 2023, doi="10.1016/j.radonc.2023.109914")),
        "Complete pain response RR 2.52 (1.58-4.01) at 3 months and 2.48 (1.23-4.99) at 6 months; overall response not different (RR 1.12 (0.74-1.70) at 3 months; 1.29 (0.97-1.72) at 6 months).",
        "Toxicity: vertebral compression fracture at 6 months (Sahgal and Sprave pooled) RR 1.50 (0.18-12.5), P=0.71; pain flare RR 1.32 (0.93-1.87), P=0.11 (direction assumed SBRT vs conventional, not explicitly confirmed); grade 1 or higher radiation dermatitis RR 0.17 (0.03-0.96), P=0.04, favouring SBRT. Myelopathy was not reported in the text or tables read.",
        "See also " + SRS + ".",
    ], read=[("full text (BINASSS copy)", "https://www.binasss.sa.cr/bibliotecas/bhm/dic23/30.pdf")], tags=["Meta-analysis"])


def _gal():
    return E("Gal 2024 (USA)", "SBRT vs conventional RT for painful spinal metastases: comparative analysis of 4 randomised trials", [
        "Pooled comparative analysis (not a formal meta-analysis) of 4 RCTs published 2018-2024: 686 patients (383 SBRT, 303 conventional). SBRT 24 Gy in 1 to 48.5 Gy in 10 fractions; conventional 8 Gy in 1 to 30 Gy in 10 fractions; median BED10 50 Gy vs 28 Gy.",
        _cite("Gal O, Rothrock RJ, Gutierrez AN, Mehta MP, Kotecha R. Pract Radiat Oncol 2024 (online June 2024; volume and pages not seen).",
              PL("Stereotactic body radiation therapy versus conventional radiation therapy for painful spinal metastases: a comparative analysis of randomized trials and practical considerations", "Gal", 2024, doi="10.1016/j.prro.2024.06.005")),
        "Complete response at 3 months 31.9% vs 14.8% (RR 2.26 (1.48-3.45), p&lt;.001); at 6 months 34.4% vs 16.3% (RR 1.83 (0.74-4.53), p=.194). Vertebral compression fracture 17.3% vs 18.4%. No significant dose-dependent effect on efficacy or safety. Myelopathy and pain flare are not given in the abstract.",
    ], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-38977158")],
       tags=["Pooled review", "Read in abstract only"])


# ---------------------------------------------------------------- after:Single_fraction (guidelines)
def _estro():
    hytec_ref = refs(GR("Sahgal 2021 (HyTEC)", "Spinal cord dose tolerance to stereotactic body radiation therapy", "Sahgal", 2021,
                        pmid=31606528, doi="10.1016/j.ijrobp.2019.09.038"))
    return G("after:Single_fraction", "ESTRO 2024: SBRT for spine metastases (toxicity)", [
        ("Myelopathy:", "keep the risk of myelopathy very low by localising the cord and thecal sac with volumetric T1/T2 MRI or CT myelography, using a cord planning risk volume (PRV) with accepted PRV cord constraints, giving cord tolerance priority over target coverage, and using high-precision delivery. The guideline quotes the HyTEC limits as ranges that include linear-quadratic conversions which HyTEC itself does not recommend (see HyTEC above)." + hytec_ref,
         "strong; high-level evidence"),
        ("Cord compression:", "SBRT is not recommended for symptomatic spinal cord or cauda equina compression.", "strong"),
        ("Steroids:", "routine prophylactic steroids are not recommended (pain flare risk is low).", "conditional; moderate"),
        ("Vertebral fracture (statements):", "fractionated SBRT is not associated with a higher vertebral fracture risk than conventional RT; single-fraction SBRT over 20 Gy is associated with a higher risk than conventional RT and fractionated SBRT.", "high-level evidence"),
        ("Background figures in the text:", "myelopathy 0.4% in a pooled analysis of more than 1,000 patients given de novo spine SBRT (the source was not checked); vertebral compression fracture 6-14% in two large multicentre analyses; acute pain flare 43% after SBRT vs 33% after conventional RT in a meta-analysis of randomised trials. Re-irradiation is outside the guideline's scope.", ""),
    ], "Guckenberger M, Andratschke N, Belka C, et al. ESTRO clinical practice guideline: stereotactic body radiotherapy for spine metastases. Radiother Oncol 2024;190:109966. "
       + PL("ESTRO clinical practice guideline: stereotactic body radiotherapy for spine metastases", "Guckenberger", 2024, doi="10.1016/j.radonc.2023.109966")
       + ". Every recommendation reached at least 75% consensus. Read at "
       + a("https://pure.amsterdamumc.nl/ws/files/150102522/Estro-clinical-practice-guideline.pdf", "Amsterdam UMC (full text)") + ".")


def _uk_sabr():
    return G("after:Single_fraction", "UK SABR Consortium 2022: spinal cord constraints", [
        ("Structure and metric:", "the cord constraints apply to 0.035 cc (D0.035cc) of the spinal cord PRV (typically 1-3 mm, depending on the platform) for vertebral lesions, with the cord contoured on co-registered MRI; for non-vertebral targets the bony spinal canal is the surrogate. The end point is myelopathy based on Sahgal (1-5% risk for 1-5 fractions).", ""),
        ("Values confirmed:", "for 8 fractions the mandatory constraint is 32 Gy to 0.035 cc of the cord PRV. The table of values for 1, 2, 3 and 5 fractions (optimal and mandatory) and the cauda equina values could not be read reliably, so they are not given here; see the published table.", ""),
        ("Scope:", "the constraints apply to SABR alone and do not apply to re-irradiation. This update supersedes the 2018 UK consensus (not read). See also " + wiki("Toxicity/UK_Consensus_SRS%26SBRT", "UK consensus SRS and SBRT") + ".", ""),
    ], "Diez P, Hanna GG, Aitken KL, et al. UK 2022 consensus on normal tissue dose-volume constraints for oligometastatic, primary lung and hepatocellular carcinoma stereotactic ablative radiotherapy. Clin Oncol (R Coll Radiol) 2022;34(5):288-300. "
       + PL("UK 2022 consensus on normal tissue dose-volume constraints for oligometastatic, primary lung and hepatocellular carcinoma stereotactic ablative radiotherapy", "Diez", 2022, doi="10.1016/j.clon.2022.02.010")
       + ". Read at " + a("https://discovery.ucl.ac.uk/id/eprint/10145084/1/Hawkins_UK%20SABR%20consensus%20constraints%20171221%20manuscript%20only%20rev1%20170122%20CLEAN%20full.pdf", "UCL Discovery (accepted manuscript)")
       + "; the constraint table came through flattened in the copy read.")


# ---------------------------------------------------------------- after:Radiobiology (re-irradiation)
def _sahgal12():
    return E("Sahgal 2012 (international, multi-institutional)", "spinal cord tolerance to SBRT re-irradiation", [
        "Pooled case-control analysis: 5 patients with myelopathy (5 segments) vs 14 without (16 segments), all after conventional RT (initial nBED about 30-50 Gy2/2, median about 40 Gy2/2) and then SBRT re-irradiation in 1-5 fractions. Thecal sac dose at the point maximum, 0.1, 1.0 and 2.0 cc; alpha/beta 2 Gy.",
        _cite("Sahgal A, Ma L, Weinberg V, et al. Reirradiation human spinal cord tolerance for stereotactic body radiotherapy. Int J Radiat Oncol Biol Phys 2012;82(1):107-116",
              PL("Reirradiation human spinal cord tolerance for stereotactic body radiotherapy", "Sahgal", 2012)),
        "SBRT point maximum nBED: no myelopathy 20.0 Gy2/2 (95% CI 10.8-29.2) vs myelopathy 67.4 Gy2/2 (51.0-83.9). Cumulative point maximum nBED: 62.3 Gy2/2 (50.3-74.3) vs 105.8 Gy2/2 (84.3-127.4). SBRT share of the total point maximum nBED 0.04-0.53 without myelopathy vs 0.54-0.78 with it.",
        "Conclusion: SBRT given at least 5 months after conventional RT, with a thecal sac point maximum nBED of 20-25 Gy2/2, appears safe; the total point maximum nBED should not exceed about 70 Gy2/2, and SBRT should be no more than about 50% of the total. Based on only 5 events.",
    ], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22055922")], tags=["Pooled review", "Read in abstract only"])


def _hytec_reirr():
    return E("HyTEC (Sahgal 2021)", "spinal cord tolerance to SBRT re-irradiation", [
        "Based on the Sahgal 2012 data set. " + PL("Spinal cord dose tolerance to stereotactic body radiation therapy", "Sahgal", 2021, pmid=31606528, doi="10.1016/j.ijrobp.2019.09.038") + ".",
        "Factors going with a lower myelopathy risk after SBRT re-irradiation (1-5 fractions): cumulative thecal sac EQD2 (alpha/beta 2) point maximum 70 Gy or less; SBRT thecal sac EQD2 point maximum 25 Gy or less; ratio of the SBRT to the cumulative thecal sac EQD2 point maximum 0.5 or less; at least 5 months before re-irradiation. The authors call these suggestions, not absolute limits.",
    ], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/31606528/"),
             ("full text (AAPM)", "https://www.aapm.org/pubs/protected_files/HyTEC/HyTEC_21_NTCP_SpinalCord.pdf")],
       tags=["Pooled review"])


def _estro_eortc():
    return E("ESTRO-EORTC consensus (Andratschke 2022, Europe)", "definition, reporting and clinical decisions for re-irradiation", [
        "Adapted Delphi consensus with a PRISMA-guided systematic review, endorsed by ESTRO and EORTC.",
        _cite("Andratschke N, Willmann J, Appelt AL, et al. European Society for Radiotherapy and Oncology and European Organisation for Research and Treatment of Cancer consensus on re-irradiation: definition, reporting, and clinical decision making. Lancet Oncol 2022;23(10):e469-e478",
              PL("European Society for Radiotherapy and Oncology and European Organisation for Research and Treatment of Cancer consensus on re-irradiation: definition, reporting, and clinical decision making", "Andratschke", 2022)),
        "Gives no organ dose limits. Statement S11 (94% agreement): for cumulative-dose toxicity, the maximum dose matters for serial organs such as the spinal cord, and the irradiated volume for parallel organs. Statement S20 (82% agreement): tissue recovery and dose discounting are still under study and no reliable recommendation is possible, except for the central nervous system and spinal cord.",
    ], read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/european-society-for-radiotherapy-and-oncology-and-european-organ/"),
             ("consensus tables (White Rose)", "https://eprints.whiterose.ac.uk/192998/6/Re-irradiation%20Consensus%20-%20Tables.pdf")],
       tags=["Consensus report"])


# ---------------------------------------------------------------- page
def pages():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Conventional fractionation:</b> QUANTEC (2010) estimates a myelopathy risk under 1% at 54 Gy and under 10% at 61 Gy in 1.8-2 Gy fractions (alpha/beta 0.87 Gy). PENTEC (2024) found myelopathy in children at lower doses when chemotherapy was given (mean 39.6 vs 49.7 Gy).</li>
<li><b>SBRT tolerance:</b> HyTEC (2021) links a cord point maximum of 12.4-14.0 Gy in 1 fraction, 17.0 Gy in 2, 20.3 Gy in 3, 23.0 Gy in 4 and 25.3 Gy in 5 to a 1-5% myelopathy risk.</li>
<li><b>Randomised trials of spine SBRT:</b> no radiation myelopathy was reported in CCTG SC.24 (24 Gy in 2 fractions, median follow-up 6.7 months), NRG/RTOG 0631 (16-18 Gy in 1 fraction; MRI cord signal change 3.6% vs 1.7% at 24 months) or DOSIS. Vertebral compression fracture: 11% vs 17% in SC.24, 19.5% vs 21.6% in RTOG 0631 (P=.59) and 19.4% vs 13.3% in DOSIS (p=.47); pooled RR 1.50 (0.18-12.5) in the Wong 2023 meta-analysis.</li>
<li><b>Palliative fractionation trials for cord compression</b> (SCORAD III, ICORG 05-03, Maranzano 2005 and 2009) do not report radiation myelopathy in the sources read: ICORG 05-03 saw none after re-treatment, and the Maranzano trials recorded no late toxicity (median follow-up 33 and 31 months). SCORAD III (median follow-up 13.3 weeks) does not mention it.</li>
<li><b>Re-irradiation:</b> HyTEC suggests a cumulative thecal sac EQD2 point maximum of 70 Gy or less, an SBRT share of 0.5 or less and at least 5 months between courses; the ESTRO-EORTC 2022 consensus gives no dose limits.</li>
</ul>""")
    # Boxes with the same place appear in reverse order of this list.
    sections = [
        top,
        S("after:Fractionated", "Palliative fractionation trials: myelopathy and late toxicity", [
            _scorad(), _icorg(), _maranzano05(), _maranzano09(), _score2(), _sc20(), _dosis()],
          intro="These randomised trials were designed for pain or ambulatory outcomes; only their toxicity findings are given here. Several had short follow-up for a late effect like myelopathy."),
        S("after:Fractionated", "Conventional fractionation: pooled tolerance estimates", [_quantec(), _schultheiss(), _pentec()]),
        _uk_sabr(),
        _estro(),
        S("after:Single_fraction", "Randomised trials of spine SBRT: toxicity", [_sc24(), _rtog0631(), _sprave(), _wong(), _gal()],
          intro="Main efficacy results are on the " + SRS + " page; the toxicity findings are given here."),
        S("after:Single_fraction", "SBRT and radiosurgery tolerance: pooled reports", [_hytec(), _quantec_srs(), _sahgal13()]),
        S("after:Radiobiology", "Re-irradiation tolerance", [_sahgal12(), _hytec_reirr(), _estro_eortc()]),
    ]
    return [(P, "Spinal cord toxicity: QUANTEC 2010, HyTEC 2021 and Sahgal 2012/2013 SBRT tolerance, PENTEC 2024 paediatric myelopathy, toxicity in SBRT trials (SC.24, RTOG 0631, Sprave 2018, DOSIS, Wong 2023, Gal 2024) and palliative fractionation trials, ESTRO 2024 and UK SABR 2022 guidance, ESTRO-EORTC 2022 re-irradiation consensus", sections)]
