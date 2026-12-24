"""Toxicity/Liver update (December 2026): RILD, normal liver tolerance, hepatic toxicity in randomised HCC
trials, SBRT meta-analyses, TACE plus RT and RILD prevention trials.

Source notes: /home/claude/notes/gi_liver.md. Figures are copied as the notes give them; tumour-control
results are left to the Liver pages. Defines pages() for scripts/gen_toxicity.py.
"""
from neoro_lib import E, S, G, HTML, a, pm, doi, wiki, tag
from tox_common import PL, GR, refs

P = "Toxicity/Liver"
HCC = wiki("Liver/HCC", "HCC")
PROTONS = wiki("Liver/HCC/Protons", "HCC: protons")
METS = wiki("Liver/Liver_Mets", "liver metastases")


def _top():
    return HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Dose limits:</b> QUANTEC (2010) set mean normal liver dose limits for a RILD risk of 5% or less: under 28 Gy (primary) and under 32 Gy (metastases) in 2 Gy fractions, and for SBRT under 13 Gy in 3 fractions or under 18 Gy in 6 fractions for primary liver cancer. HyTEC found that these SBRT limits go with a probability of grade 3 liver enzyme elevation under 20%. The ASTRO 2022 guideline gives limits by Child-Pugh class and does not recommend 3-fraction SBRT for Child-Pugh B.</li>
<li><b>Randomised trials in HCC:</b> in NRG/RTOG 1112, adding SBRT to sorafenib did not significantly increase treatment-related grade 3 or higher adverse events (42% vs 47%, p=0.52). In STEREO (SBRT vs RFA) most adverse events were grade 1-2. In NRG-GI003 (congress report), grade 3 or higher treatment-related events were 11% with protons vs 24% with photons (p=0.09, not significant).</li>
<li><b>Meta-analyses of SBRT for HCC (observational studies):</b> pooled grade 3 or higher hepatic complications were 4.7% (32 studies) and 4.0% (6 studies); Child-Pugh class was linked to severe hepatic complications.</li>
<li><b>TACE plus RT:</b> in TACERTE, adding 54 Gy conformal RT to TACE raised liver-related (portal hypertension) grade III-IV events from 6.3% to 21.4% (p=0.01). A Cochrane review found more bilirubin elevation with the combination (RR 2.69), at very low certainty.</li>
<li><b>Preventing liver injury:</b> in two small randomised trials after liver brachytherapy, enoxaparin, pentoxifylline and ursodeoxycholic acid reduced focal liver injury at 6 weeks (45.5% vs 90.9%) but not at 12 weeks; pentoxifylline with ursodeoxycholic acid made no difference and was poorly tolerated.</li>
</ul>""")


# ---------------------------------------------------------------- pooled reports (Normal_Liver_Tolerance)
def _pooled():
    quantec = E("QUANTEC (Pan 2010)", "radiation-associated liver injury: definitions and dose limits", [
        "Pooled review of whole-liver, partial-liver conformal RT and SBRT series with NTCP modelling. Pan CC, Kavanagh BD, Dawson LA, et al. Int J Radiat Oncol Biol Phys 2010;76(3 Suppl):S94-100. "
        + PL("Radiation-associated liver injury", "Pan", 2010, pmid=20171524, doi="10.1016/j.ijrobp.2009.06.092") + ".",
        "Definitions: classic RILD is anicteric hepatomegaly and ascites with alkaline phosphatase over 2 times the upper limit of normal or baseline, about 2 weeks to 3 months after RT (pathology: central venous occlusion with secondary hepatocyte necrosis). Non-classic RILD (about 1 week to 3 months after RT) is transaminases over 5 times the upper limit of normal (or CTCAE grade 4 if baseline was over 5 times), or a worsening of the Child-Pugh score by 2 points or more, without classic RILD. Transient CT density changes 2-3 months after RT are not RILD and should not be mistaken for progression.",
        "Whole liver: RILD in 1/8 patients at 30-35 Gy over 3-4 weeks and 12/27 (44%) above 35 Gy (Ingold 1965); RTOG 84-05 had 0/122 RILD at 27-30 Gy (1.5 Gy twice daily) vs 5/51 (9.8%) at 33 Gy.",
        "Partial liver: crude RILD rates 7-19% across six series (Michigan, Taipei, Shanghai, Guangdong, two Korean series), with higher mean normal liver dose in patients with RILD (e.g. Michigan, 203 patients, 9.4%: 37 vs 31.3 Gy). In Michigan no classic RILD occurred with mean liver dose under 31 Gy; 5% risk at a mean dose of 28 Gy (primary) and 32 Gy (metastases), in 2 Gy fractions (alpha/beta 2 Gy). Small volumes tolerated up to 90 Gy.",
        "Lyman NTCP parameters: Child-Pugh A without hepatitis B, n 0.86-1.1, m 0.12-0.31, TD50 39.8-46.1 Gy; hepatitis B or Child-Pugh B, n 0.26-0.7, m 0.4-0.43, TD50 23-50 Gy. At 4-6 Gy per fraction, the mean liver dose for a 5% risk of liver toxicity was about 23 Gy for Child-Pugh A vs about 6 Gy for Child-Pugh B.",
        "SBRT: at Princess Margaret 17% of patients with HCC or intrahepatic cholangiocarcinoma moved from Child-Pugh A to B within 3 months (median mean liver dose 17.5 Gy); in 68 patients with liver metastases (28-60 Gy in 6 fractions) the 95% CI for serious liver toxicity within 3 months was 0-5.3%. After intraoperative RT of 20 Gy, extrahepatic portal vein occlusion occurred in 12/53.",
        "Recommended limits (RILD risk 5% or less): palliative whole liver 30 Gy in 2 Gy fractions or 21 Gy in 7 fractions (metastases) and 28 Gy in 2 Gy fractions or 21 Gy in 7 fractions (primary). Partial liver, mean normal liver dose (liver minus GTV) in 2 Gy fractions: under 28 Gy (primary), under 32 Gy (metastases). SBRT mean normal liver dose: primary under 13 Gy in 3 fractions or under 18 Gy in 6; metastases under 15 Gy in 3 or under 20 Gy in 6; primary with Child-Pugh B under 6 Gy (4-6 Gy per fraction). Critical volume: at least 700 cc of normal liver receiving 15 Gy or less in 3-5 fractions.",
        "Conclusion: Child-Pugh B/C and hepatitis B patients are more susceptible to RILD, with a smaller volume effect; the limits are uncertain and long-term liver and biliary injury is poorly characterised. Classic RILD has no established treatment beyond supportive care, and many patients die of liver failure. The authors advise screening for and treating hepatitis B and C before RT, and note that LQ conversion may be inadequate at SBRT fraction sizes. Figures were read through a summarising tool, not verbatim.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4388033/")], tags=["Pooled review"])

    hytec = E("HyTEC (Miften 2018, AAPM working group)", "dose-volume effects for liver SBRT", [
        "Pooled review and NTCP modelling of 12 SBRT studies (about 541 patients by a sum of the study table; the authors do not state a total). Miften M, Vinogradskiy Y, Moiseenko V, et al. Int J Radiat Oncol Biol Phys, published online January 2018; print in the 2021 HyTEC issue (volume and pages not verified). "
        + PL("Radiation Dose-Volume Effects for Liver SBRT", "Miften", 2018, pmid=29482870, doi="10.1016/j.ijrobp.2017.12.290") + ".",
        "Endpoints modelled: grade 3 or higher liver enzyme elevation (5 studies, 17/288 events), grade 2 or higher GI toxicity (7 studies, 99/278) and grade 3 or higher GI toxicity (8 studies, 25/399). RILD and Child-Pugh increase were not pooled.",
        "Grade 3 or higher liver enzymes vs mean liver dose: D50 40.8 Gy (95% CI 25.5-infinity), gamma50 0.95 (0.58-1.44); the fit was not significant (p=0.10), so dose independence could not be excluded. Grade 2 or higher GI vs prescription dose: D50 48.0 Gy (43.6-65.9), D10 18.4 Gy, D20 28.6 Gy. Grade 3 or higher GI: D50 87.1 Gy (69.1-194.4), D10 50.6 Gy, D20 63.1 Gy.",
        "Individual studies: grade 3 or higher liver enzyme rates 0% to 24% (Goodman 0/26 to Tse 10/41). Grade 3 or higher GI toxicity 11/118 (9.3%) in studies using the 700 cc under 15-17 Gy guideline. Child-Pugh decline in 10-30% of patients with primary liver cancer. Grade 5 liver failure: Bujold 3/102, Barney 1/9, and Andolino 4/8 among patients with baseline Child-Pugh score 8 or more. Son et al.: rV10Gy predicted grade 2 or higher hepatic toxicity (p=0.022) and rV18Gy Child-Pugh progression (p=0.05).",
        "Constraints: the QUANTEC SBRT mean liver dose limits correspond to a probability of grade 3 liver enzyme elevation under 20%; at least 700 cc under 15 Gy (or 17 Gy) is used for planning but was not modelled; a mean prescription dose of 50 Gy in 3-6 fractions gives a grade 3 or higher GI risk under 10%. Velec et al. suggested a mean liver dose under 18 Gy in 6 fractions for liver function decline in HCC; Son et al. suggested sparing at least 800 cc (the dose value could not be read in the source).",
        "Conclusion: the QUANTEC recommendations remain reasonable for liver enzyme changes and GI toxicity; the authors call for standardised reporting (absolute DVHs, liver minus GTV volume, Child-Pugh and ALBI).",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6095822")], tags=["Pooled review"])

    pentec = E("PENTEC (Hall 2024)", "liver late effects in childhood cancer survivors treated with RT", [
        "Pooled review: 2,103 reports on hepatic sinusoidal obstruction syndrome (SOS) and liver failure in children screened, 241 reviewed in full; NTCP model for SOS after whole-liver RT. Hall MD, Howell RM, Jackson A, et al. Int J Radiat Oncol Biol Phys 2024;119(2):575-587. "
        + PL("Liver late effects in childhood cancer survivors treated with radiation therapy: a PENTEC comprehensive review", "Hall", 2024, pmid=37480885, doi="10.1016/j.ijrobp.2023.06.002") + ".",
        "SOS after whole-liver RT was associated with RT dose (p=0.006) and non-alkylating chemotherapy (p=0.01); age under 20 at RT was borderline (p=0.058). Predicted SOS risk (whole liver, EQD2 alpha/beta 3 Gy): about 2% at 0 Gy, 6.1% at 10 Gy and 14.5% at 20 Gy.",
        "Wilms tumour: right flank RT had more observed SOS than left flank; data were insufficient for a partial-liver model. In a phantom, mean liver dose with flank RT of 10.8 Gy was 2.16 +/- 1.15 Gy (left) vs 6.54 +/- 2.50 Gy (right). Late liver injury data were sparse, suggesting low rates of severe toxicity after treatment of common childhood cancers.",
        "Conclusion: the abstract gives no explicit constraint; SOS risk is about 6% or less for whole-liver doses under 10 Gy, and the models may inform future paediatric constraints.",
    ], read=[("abstract (MSK)", "https://synapse.mskcc.org/synapse/works/216421")], tags=["Pooled review", "Read in abstract only"])

    return S("after:Normal_Liver_Tolerance", "Pooled reports: QUANTEC, HyTEC and PENTEC", [quantec, hytec, pentec])


# ---------------------------------------------------------------- guidelines (Normal_Liver_Tolerance)
def _astro():
    table = ('<table class="wikitable"><caption>Mean liver (liver minus GTV) dose, as "a starting point" (converted from cGy)</caption>'
             "<tr><th></th><th>3 fractions</th><th>5 fractions</th><th>15 fractions</th><th>20 or more fractions</th><th>Endpoint</th></tr>"
             "<tr><td>Non-cirrhotic</td><td>&lt;12-15 Gy</td><td>&lt;15-18 Gy</td><td>&lt;24 Gy</td><td>&lt;32 Gy</td><td>RILD</td></tr>"
             "<tr><td>Child-Pugh A</td><td>&lt;10-12 Gy</td><td>&lt;13-15 Gy</td><td>&lt;20 Gy</td><td>&lt;30 Gy</td><td>Child-Pugh increase of 2 or more at 3 months; RILD</td></tr>"
             "<tr><td>Child-Pugh B</td><td>not recommended</td><td>&lt;8-10 Gy</td><td>&lt;16 Gy</td><td>&lt;24 Gy</td><td></td></tr>"
             "</table>")
    return G("after:Normal_Liver_Tolerance", "ASTRO 2022: external beam RT for primary liver cancers (summary)", [
        ("Liver dose:", "liver dose outside the GTV should be evaluated and minimised to reduce the risk of RILD.", "strong, moderate quality"),
        ("Technique:", "IMRT or protons for dose-escalated ultra- or moderately hypofractionated RT for HCC.", "strong, moderate quality"),
        ("Motion and image guidance:", "motion management and daily image guidance.", "strong, low quality"),
        ("Dose by Child-Pugh class:", "Child-Pugh A: ultrahypofractionation 40-50 Gy in 3-5 fractions. Child-Pugh B: 30-40 Gy in 5 fractions; 3-fraction SBRT is not recommended, as \"CP class B patients are at very high risk of decompensation\".", ""),
        ("Normal liver and bile ducts:", table + "Central bile ducts: D0.03cc under 35.7 Gy with ultrahypofractionation (endpoint stenosis).", ""),
    ], "Apisarnthanarax S, Barry A, Cao M, et al. External beam radiation therapy for primary liver cancers: an ASTRO clinical practice guideline. Pract Radiat Oncol 2022;12(1):28-51 (volume and pages from the ASCO Post; issue number not seen). "
       + PL("External Beam Radiation Therapy for Primary Liver Cancers: An ASTRO Clinical Practice Guideline", "Apisarnthanarax", 2022, doi="10.1016/j.prro.2021.09.004")
       + ". Read at " + a("https://guidelinecentral.com/guideline/1226115", "Guideline Central (summary of recommendations and tables)")
       + " and the " + a("https://ascopost.com/articles/2022/02-february/astro-issues-clinical-guideline-on-external-beam-radiation-therapy-for-primary-liver-cancers/", "ASCO Post")
       + "; the full guideline was not read.")


def _uk():
    table = ('<table class="wikitable"><caption>Liver (liver minus GTV for liver lesions)</caption>'
             "<tr><th>Constraint</th><th>3 fractions</th><th>5 fractions</th></tr>"
             "<tr><td>D700cc (at least 700 cc below this dose)</td><td>optimal 15 Gy; mandatory 17 Gy</td><td>15 Gy (newly added, optimal)</td></tr>"
             "<tr><td>Mean dose</td><td>optimal 13 Gy; mandatory 15 Gy</td><td>optimal 13 Gy; mandatory 15.2 Gy</td></tr>"
             "</table>")
    return G("after:Normal_Liver_Tolerance", "UK SABR consensus 2022: liver constraints", [
        ("Liver:", table + "A one-fraction D700cc value and a V10Gy entry are also listed, but their column placement could not be confirmed in the manuscript read, so they are not shown; check against the published table.", ""),
        ("Who the constraints apply to:", "patients with liver function of Child-Pugh A6 at worst. For HCC, the optimal 3-fraction mean liver dose should be treated as mandatory.", ""),
        ("Several liver lesions:", "5 fractions, each lesion meeting all constraints, treated at least 40 hours apart.", ""),
        ("Common bile duct:", "D0.1cc 50 Gy (3 and 5 fractions).", "weak evidence"),
    ], "Diez P, Hanna GG, Aitken KL, et al. UK 2022 consensus on normal tissue dose-volume constraints for oligometastatic, primary lung and hepatocellular carcinoma stereotactic ablative radiotherapy. Clin Oncol (R Coll Radiol) 2022;34(5):288-300. "
       + PL("UK 2022 consensus on normal tissue dose-volume constraints for oligometastatic, primary lung and hepatocellular carcinoma stereotactic ablative radiotherapy", "Diez", 2022, doi="10.1016/j.clon.2022.02.010")
       + ". Read at " + a("https://discovery.ucl.ac.uk/id/eprint/10145084/1/Hawkins_UK%20SABR%20consensus%20constraints%20171221%20manuscript%20only%20rev1%20170122%20CLEAN%20full.pdf", "UCL Discovery (accepted manuscript, full text)")
       + ". The table layout in the manuscript was ambiguous to the tool used to read it; the values shown should be checked against the published table.")


def _degro():
    return G("after:Normal_Liver_Tolerance", "DEGRO/DGMP 2024: SBRT dose prescription, liver section", [
        ("Liver function:", "Child-Pugh and ALBI must be considered; with a Child-Pugh score of 8 or more, SBRT only with caution, given limited safety evidence.", ""),
        ("Dose constraints:", "strict adherence to dose constraints to avoid RILD, as fatal RILD has been seen in cirrhotic HCC; grade 3 or higher central hepatobiliary toxicity is reported in up to 22%. The text gives no numeric liver constraints.", ""),
    ], "Brunner TB, Boda-Heggemann J, Bürgy D, et al. Dose prescription for stereotactic body radiotherapy: general and organ-specific consensus statement from the DEGRO/DGMP Working Group Stereotactic Radiotherapy and Radiosurgery. Strahlenther Onkol 2024;200:737-750. "
       + PL("Dose prescription for stereotactic body radiotherapy: general and organ-specific consensus statement from the DEGRO/DGMP Working Group Stereotactic Radiotherapy and Radiosurgery", "Brunner", 2024, doi="10.1007/s00066-024-02254-2")
       + ". Read at " + a("https://link.springer.com/article/10.1007/s00066-024-02254-2", "Springer (full text)") + ".")


# ---------------------------------------------------------------- randomised trials (Hepatocellular_Carcinoma_Tolerance)
def _rcts():
    rtog1112 = E("NRG/RTOG 1112 (USA, Canada, Asia)", "SBRT then sorafenib vs sorafenib alone for HCC", [
        "Randomised phase III, 1:1; 193 randomised, 177 eligible; closed early because standard systemic therapy changed. 74.0% had macrovascular invasion; all Child-Pugh A (score 5 in 75%, score 6 in 25%). SBRT 27.5-50 Gy in 5 fractions (median 35 Gy), dose individualised by mean liver (minus GTV) dose.",
        "Dawson LA, Winter KA, Knox JJ, et al. JAMA Oncol 2025;11(2):136-144. "
        + PL("Stereotactic body radiotherapy vs sorafenib alone in hepatocellular carcinoma: NRG Oncology/RTOG 1112", "Dawson", 2025, pmid=39699905, doi="10.1001/jamaoncol.2024.5403") + " (erratum " + doi("10.1001/jamaoncol.2025.0928") + ").",
        "Median follow-up 13.2 months (33.7 months in survivors).",
        "Toxicity: treatment-related grade 3 or higher adverse events 37/88 (42%) with sorafenib vs 39/83 (47%) with SBRT plus sorafenib, p=0.52 (the grade 3 and 4 counts in the body add up to 35/88 and 38/83). Treatment-related grade 5: 2 with sorafenib (liver failure; death not otherwise specified) vs 1 with SBRT (lung infection). All-cause grade 5: 7% vs 2%. Grade 3 GI bleeding 5% in each arm. Discontinuation for adverse events 13% vs 27%. Quality of life improved at 6 months in 10% vs 35%. Hepatic-specific results (Child-Pugh, ALBI) are in a supplement that was not read.",
        "Conclusion: SBRT added to sorafenib improved progression-free survival and gave a clinically meaningful but not significant overall survival gain, without a significant increase in treatment-related grade 3 or higher events. Survival results are on the " + HCC + " page.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11843352/"), ("abstract (MSK)", "https://synapse.mskcc.org/synapse/works/223190")])

    stereo = E("STEREO (Korea; NCT05433701)", "SBRT vs radiofrequency ablation for small (1-3 cm) HCC", [
        "Randomised phase III non-inferiority trial; 178 randomised 1:1, unresectable primary or recurrent HCC of 1-3 cm; per-protocol 170 (SBRT 102, RFA 68). 18 (20.2%) crossed from RFA to SBRT because RFA was technically infeasible, and 2 (2.2%) the other way. SBRT dose not read.",
        "Jung J, Kim SY, Lee SJ, et al. J Clin Oncol 2026 (online 17 December 2026). "
        + PL("SBRT vs radiofrequency ablation for small unresectable hepatocellular carcinoma: STEREO randomized trial", "Jung", 2026, pmid=43204798, doi="10.1200/JCO-26-01003")
        + ". One aggregator listed different first authors; the Europe PMC record is used here.",
        "Toxicity: most adverse events were grade 1-2 in both arms; no treatment-related deaths. Grade 3 or higher rates and liver function data were not in the abstract read.",
        "Conclusion: SBRT was non-inferior for 2-year local progression-free survival (92.0% vs 89.7%) and is a feasible alternative to RFA, especially when RFA is technically infeasible.",
    ], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43204798&format=json&resultType=core"),
             ("news report (Targeted Oncology)", "https://www.targetedonc.com/view/sbrt-vs-radiofrequency-ablation-small-unresectable-hcc")],
       tags=["Read in abstract only"])

    xi = E("Sun Yat-sen University (Xi 2025, China; NCT04047173)", "SBRT vs radiofrequency ablation for recurrent small HCC", [
        "Randomised, open-label, single-institution trial (phase not stated in the sources read); 166 randomised 1:1, recurrent HCC under 5 cm; 88% hepatitis B related; over 90% Child-Pugh score 5. SBRT median 45 Gy (IQR 42-48) in 3 fractions.",
        "Xi M, Yang Z, Hu L, et al. J Clin Oncol 2025;43:1073-1082. "
        + PL("Radiofrequency Ablation Versus Stereotactic Body Radiotherapy for Recurrent Small Hepatocellular Carcinoma: A Randomized, Open-Label, Controlled Trial", "Xi", 2025, doi="10.1200/JCO-24-01532") + ".",
        "Median follow-up 42.8 months (SBRT) and 42.9 months (RFA).",
        "Toxicity: most adverse events grade 1-2; one grade 3-4 event per arm (thrombocytopenia with SBRT, pneumothorax with RFA). According to a commentary, the trial did not assess the effect of SBRT on liver function.",
        "3-year local progression-free survival 84.3% vs 67.3% (HR 0.45, 0.24-0.87) and 3-year overall survival 90.3% vs 91.0%, as reported in secondary sources. The journal abstract could not be opened, so the authors' conclusion was not read.",
    ], read=[("summary (2 Minute Medicine)", "https://2minutemedicine.com/radiofrequency-ablation-vs-stereotactic-body-radiotherapy-for-recurrent-hcc"),
             ("commentary (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13071743/")],
       tags=["Secondary report only"])

    kim = E("National Cancer Center Korea (Kim 2021; NCT01963429)", "proton beam therapy vs radiofrequency ablation for recurrent or residual HCC", [
        "Randomised phase III non-inferiority trial; 144 in the intention-to-treat analysis (72 per arm), recurrent or residual HCC under 3 cm, 2 tumours or fewer; 6 crossed from protons to RFA and 19 from RFA to protons (per-protocol 80 vs 56). Proton dose not read.",
        "Kim TH, Koh YH, Kim BH, et al. J Hepatol 2021;74(3):603-612. "
        + PL("Proton beam radiotherapy vs radiofrequency ablation for recurrent hepatocellular carcinoma: a randomized phase III trial", "Kim", 2021, pmid=33031846, doi="10.1016/j.jhep.2020.09.026") + ".",
        "Toxicity: the commonest adverse events were radiation pneumonitis (32.5%) and decreased leukocytes (23.8%) with protons, and increased ALT (96.4%) and abdominal pain (30.4%) with RFA. No grade 4 events or deaths in either arm. The abstract does not give the grades of the commoner events.",
        "Conclusion: protons were non-inferior for local progression-free survival and were safe. Efficacy results are on the " + PROTONS + " page.",
    ], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33031846&format=json&resultType=core"),
             ("abstract (BVS)", "https://pesquisa.bvsalud.org/infofrontera/resource/en/mdl-33031846")],
       tags=["Read in abstract only"])

    comito = E("Humanitas (Comito 2022, Italy; NCT02323360)", "SBRT vs repeat TAE/TACE after incomplete TACE for inoperable HCC", [
        "Randomised phase III, single centre, closed early (slow accrual); 40 randomised (SBRT 21, TAE/TACE 19). SBRT median 60 Gy (30-75) in a median of 6 fractions (3-10), median BED 88 Gy10.",
        "Comito T, Loi M, Franzese C, et al. Curr Oncol 2022;29(11):8802-8813. "
        + PL("SBRT vs repeat TAE/TACE after incomplete TACE in inoperable hepatocellular carcinoma: a randomized trial", "Comito", 2022, pmid=36421345, doi="10.3390/curroncol29110692") + ".",
        "Median follow-up 20 months (3-56).",
        "Toxicity: no grade 3 or higher events with SBRT vs 1 (sepsis with pleural effusion) with TAE/TACE; no grade 4-5; any toxicity in 3 vs 2 patients. RILD and Child-Pugh change were not reported as numbers.",
        "Conclusion: SBRT was effective after incomplete TACE (1-year local control 84% vs 23%); the short follow-up may underestimate late toxicity.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9689962")])

    gi003 = E("NRG-GI003 (USA; NCT03186898)", "protons vs photons for HCC", [
        "Randomised phase III, stopped for futility at interim analysis; 116 randomised, 115 eligible (57 protons, 58 photons), 2017-2026. Child-Pugh A or B7 (93% Child-Pugh A), 1-3 tumours. 5 fractions (30-50 Gy) or 15 fractions (37.5-67.5 Gy), dose individualised by mean liver-minus-GTV dose.",
        "Hong TS, et al. Initial results of NRG Oncology NRG-GI003: a phase III randomized trial of protons vs photons. ASTRO 68th Annual Meeting 2026, plenary abstract 2. Not yet published in a journal.",
        "Median follow-up 20 months (0.13-81.7).",
        "Toxicity: grade 3 or higher treatment-related adverse events 11% with protons vs 24% with photons (p=0.09, not significant). Hepatic toxicity, Child-Pugh or ALBI change and lymphopenia by arm were not reported in the abstract.",
        "Conclusion: protons did not improve overall or progression-free survival, local progression or adverse events (24-month overall survival 56.2% vs 69.3%). See " + PROTONS + ".",
    ], read=[("congress abstract (ASTRO)", "https://amportal.astro.org/sessions/sh-04-22963/initial-results-of-nrg-oncology-nrg-gi003-a-phase-iii-randomized-trial-of-protons-vs-photons-114205"),
             ("ASTRO daily news", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/tuesday/abstract-2")],
       tags=["Congress report only"])

    return S("after:Hepatocellular_Carcinoma_Tolerance", "Hepatic and other toxicity in randomised trials of RT for HCC",
             [rtog1112, stereo, xi, kim, comito, gi003],
             intro="Tumour-control results of these trials are on the " + HCC + " pages; only toxicity findings are given here.")


def _metas():
    rim = E("Rim 2019 (Korea)", "SBRT for HCC: meta-analysis of observational studies", [
        "32 studies, 1,950 patients; median dose 83.3 Gy10 EQD2 (range 48-114.8). Rim CH, Kim HJ, Seong J. Radiother Oncol 2019;131:135-144. "
        + PL("Clinical feasibility and efficacy of stereotactic body radiotherapy for hepatocellular carcinoma: a systematic review and meta-analysis of observational studies", "Rim", 2019, doi="10.1016/j.radonc.2018.12.005") + ".",
        "Pooled grade 3 or higher hepatic complications 4.7% (95% CI 3.4-6.5) and grade 3 or higher GI complications 3.9% (2.6-5.6). On meta-regression, Child-Pugh class was significantly correlated with grade 3 or higher hepatic complications (p=0.013).",
        "Conclusion: severe complications were rare, but liver function should be considered to avoid serious hepatic toxicity.",
    ], read=[("abstract (Korea University)", "https://scholar.korea.ac.kr/handle/2021.sw.korea/67774?mode=full")],
       tags=["Meta-analysis", "Observational studies", "Read in abstract only"])

    long_ = E("Long 2021 (China)", "SBRT for small liver-confined HCC: meta-analysis of observational studies", [
        "14 studies (12 retrospective, 2 prospective), 1,238 patients with 1-3 lesions of 6 cm or less and no nodal or extrahepatic disease. Long Y, Liang Y, Li S, et al. Radiat Oncol 2021;16:68. "
        + PL("Therapeutic outcome and related predictors of stereotactic body radiotherapy for small liver-confined HCC: a systematic review and meta-analysis of observational studies", "Long", 2021, pmid=33832536, doi="10.1186/s13014-021-01761-1") + ".",
        "Pooled grade 3 or higher hepatic complications 4.0% (95% CI 2.0-8.0; 6 studies). RILD 14.7% (7.4-24.7; 4 studies) in the abstract; the results section gives 15.0% (8.0-22.0).",
        "Conclusion: SBRT was effective, but the evidence is of low quality (observational and heterogeneous).",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8034166")],
       tags=["Meta-analysis", "Observational studies"])

    petrelli = E("Petrelli 2018 (Italy)", "SBRT for colorectal liver metastases: systematic review", [
        "18 studies, 656 patients. Petrelli F, Comito T, Barni S, et al. Radiother Oncol 2018 (online 9 July 2018; volume and pages not read). "
        + PL("Stereotactic body radiotherapy for colorectal cancer liver metastases: a systematic review", "Petrelli", 2018) + ".",
        "Liver toxicity: mild to moderate 30.7%, severe 8.7% (the abstract does not define severe as grade 3 or higher). Efficacy results are on the " + METS + " page.",
    ], read=[("abstract (theMednet)", "https://themednet.org/publications/stereotactic-body-radiotherapy-for-colorectal-cancer-liver-metastases-a-systematic-review")],
       tags=["Systematic review", "Read in abstract only"])

    return S("after:Hepatocellular_Carcinoma_Tolerance", "Meta-analyses: hepatic toxicity after SBRT", [rim, long_, petrelli])


# ---------------------------------------------------------------- TACE + RT (Radiation_+_Chemotherapy)
def _tace():
    start = E("START (Asan, Korea; NCT01901692)", "TACE plus RT vs sorafenib for HCC with macroscopic vascular invasion", [
        "Randomised, open-label, single centre (phase II per the trial registration; not confirmed on the page read); 90 Child-Pugh A patients, 1:1. Sorafenib 400 mg twice daily (45; 44 in the safety analysis) vs TACE plus 3D conformal RT 45 Gy in 2.5-3.0 Gy fractions starting within 3 weeks of the first TACE (45); median delivered dose 40 Gy (IQR 30-45). Liver dose constraints not reported.",
        "Yoon SM, Ryoo BY, Lee SJ, et al. JAMA Oncol 2018;4(5):661-669. "
        + PL("Efficacy and safety of TACE plus RT vs sorafenib in hepatocellular carcinoma with macroscopic vascular invasion: a randomized clinical trial", "Yoon", 2018, pmid=29543938, doi="10.1001/jamaoncol.2017.5847") + ".",
        "Toxicity: any adverse event 93.2% (sorafenib) vs 91.1% (TACE plus RT); serious adverse events in 5 patients per arm; one transient grade 3 bilirubin elevation with TACE plus RT and no discontinuation for hepatic decompensation; sorafenib dose reduced in 31.8%. Grade 3 or higher events by arm are in supplementary tables that were not read.",
        "Conclusion: TACE plus RT was well tolerated, though the trial was too small to estimate adverse event rates precisely, and most patients had hepatitis B related HCC. Efficacy results are on the " + HCC + " page.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5885246")], tags=["Randomised phase II"])

    tacerte = E("TACERTE (France; NCT01300143)", "TACE plus conformal RT vs TACE alone for HCC", [
        "Randomised, multicentre, open-label; closed early for poor accrual; 120 randomised (TACE alone 64, TACE plus RT 56; 174 planned). Mono- or pauci-nodular HCC not eligible for curative treatment. RT 54 Gy in 18 fractions of 3 Gy, 10-15 days after a single TACE; control arm 2-3 TACE.",
        "Féray C, Campion L, Mathurin P, et al. JHEP Rep 2023 (online 29 January 2023), article 100689. "
        + PL("TACE and conformal radiotherapy vs. TACE alone for hepatocellular carcinoma: a randomised controlled trial", "Féray", 2023, doi="10.1016/j.jhepr.2023.100689") + ".",
        "Follow-up at least 36 months.",
        "Toxicity: grade III-IV adverse events within 90 days 38% vs 39% (p=0.84) and after 90 days 22% vs 38% (p=0.060). Liver-related or portal hypertension grade III-IV events (ascites, encephalopathy, haematemesis) 6.3% (4/64) vs 21.4% (12/56), p=0.01; HR 3.79 (1.25-11.48). Haematemesis was more frequent with RT (p&lt;0.01). No classic or non-classic RILD was reported.",
        "Conclusion: TACE plus RT tended to improve local control but not progression-free or overall survival, and caused more liver-related (portal hypertension) grade III-IV events; the trial was underpowered.",
    ], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10017427/")], tags=["Randomised phase II"])

    cochrane = E("Cochrane review (Lu 2019)", "TACE followed by 3D conformal RT vs TACE alone for HCC", [
        "8 randomised trials, 632 participants, all at high risk of bias. Lu L, Zeng J, Wen Z, et al. Cochrane Database Syst Rev 2019;(2):CD012244. "
        + PL("Transcatheter arterial chemoembolisation followed by three-dimensional conformal radiotherapy versus transcatheter arterial chemoembolisation alone for primary hepatocellular carcinoma in adults", "Lu", 2019, pmid=30776082, doi="10.1002/14651858.CD012244.pub2") + ".",
        "Toxicity: no trial reported serious adverse events. Elevated total bilirubin RR 2.69 (1.34-5.40; 2 trials, 172 participants); elevated transaminases RR 1.67 (0.66-4.27; 4 trials, 280); leukopenia RR 1.12 (0.92-1.34; 5 trials, 438); all very low certainty.",
        "Conclusion: TACE plus 3D conformal RT may lower mortality (3-year mortality RR 0.80, 0.73-0.88, low certainty) but with more bilirubin elevation; the evidence is of low to very low certainty.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6378926")], tags=["Systematic review", "Meta-analysis"])

    huo = E("Huo and Eslick 2015 (Australia)", "TACE plus RT vs TACE alone for HCC: meta-analysis", [
        "25 trials (11 of them randomised), 2,577 patients. Huo YR, Eslick GD. JAMA Oncol 2015;1(6):756-765. "
        + PL("Transcatheter arterial chemoembolization plus radiotherapy compared with chemoembolization alone for hepatocellular carcinoma: a systematic review and meta-analysis", "Huo", 2015, pmid=26182200, doi="10.1001/jamaoncol.2015.2189") + ".",
        "Toxicity: the combination was associated with more gastroduodenal ulcers and higher ALT and total bilirubin; effect sizes are not in the abstract.",
        "Conclusion: TACE plus RT was more beneficial than TACE alone (1-year survival OR 1.36, 1.19-1.54).",
    ], read=[("abstract (Europe PMC)", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22chemoembolization%20plus%20radiotherapy%20compared%20with%20chemoembolization%20alone%22&format=json&resultType=core")],
       tags=["Meta-analysis", "Read in abstract only"])

    return S("after:Radiation_+_Chemotherapy", "RT combined with chemoembolisation (TACE): liver toxicity", [start, tacerte, cochrane, huo])


# ---------------------------------------------------------------- RILD prevention (RILD)
def _prevention():
    seid = E("Magdeburg (Seidensticker 2014, Germany)", "enoxaparin, pentoxifylline and ursodeoxycholic acid vs no medication to prevent liver injury after brachytherapy", [
        "Randomised pilot trial, stopped early after an interim analysis; 30 randomised (per-protocol 22, 11 per arm; 26 in the intention-to-treat threshold analysis). Single-fraction CT- or MRI-guided interstitial HDR brachytherapy (at least 20 Gy) for colorectal liver metastases. Treatment arm: 8 weeks of enoxaparin 40 mg daily, pentoxifylline 400 mg three times daily and ursodeoxycholic acid 250 mg three times daily.",
        "Seidensticker M, Seidensticker R, Damm R, et al. PLoS One 2014;9(11):e112731 (volume and issue inferred from the DOI). "
        + PL("Prospective randomized trial of enoxaparin, pentoxifylline and ursodeoxycholic acid for prevention of radiation-induced liver toxicity", "Seidensticker", 2014, doi="10.1371/journal.pone.0112731") + ".",
        "Visits at 6 and 12 weeks (optional 24 weeks).",
        "Minimal mean threshold dose for focal liver injury at 6 weeks (primary endpoint): 19.1 vs 14.6 Gy (per-protocol, p=0.011); intention-to-treat 18.5 vs 14.2 Gy (p=0.007). At 12 weeks 19.0 vs 16.4 Gy (p=0.069). Focal radiation-induced liver injury on MRI at 6 weeks 45.5% vs 90.9% (p=0.022); at 12 weeks 90.9% in both arms.",
        "Toxicity: no RILD in either arm; no grade 3-4 bilirubin or albumin changes; one grade 3 bile duct bleed (treatment arm); nausea and diarrhoea with the drugs.",
        "Conclusion: the combination reduced focal liver injury at 6 weeks, but the effect was lost at 12 weeks after the drugs were stopped, suggesting delay rather than prevention.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4231047")], tags=["Randomised phase II"])

    damm = E("Magdeburg (Damm 2023, Germany)", "pentoxifylline and ursodeoxycholic acid vs no drug after HDR liver brachytherapy", [
        "Randomised (phase not stated), stopped after a safety report; 36 enrolled (18 per arm, 16 per arm analysed), non-cirrhotic liver metastases. Single-fraction HDR brachytherapy 25 Gy (colorectal), 20 Gy (cholangiocarcinoma) or 15 Gy (other). Pentoxifylline 400 mg three times daily and ursodeoxycholic acid 250 mg three times daily for 3 months.",
        "Damm R, Wybranska J, Hass P, et al. J Cancer Res Clin Oncol 2023 (online 11 May 2023; journal inferred from the DOI). "
        + PL("Prevention of radiation-induced liver toxicity after interstitial HDR brachytherapy by pentoxifylline and ursodeoxycholic acid: patient compliance and outcome in a randomized trial", "Damm", 2023, doi="10.1007/s00432-023-04832-w") + ".",
        "Assessments to 6 months.",
        "Threshold dose for focal liver injury at 6 weeks 13.8 +/- 5.6 vs 14.5 +/- 5.6 Gy (per-protocol, p=0.76); intention-to-treat 14.5 vs 14.5 Gy (p=0.98); no difference at 3 or 6 months. Bilirubin stayed normal in both groups.",
        "Toxicity: adverse events attributed to pentoxifylline in 12/17 (70.6%); 41.2% stopped it and only 47.1% completed per protocol; more adverse events (p=0.021) and more severe adverse events (p=0.04) with treatment.",
        "Conclusion: the primary endpoint was not met (underpowered); the authors say pentoxifylline cannot be recommended for this purpose because of its toxicity, and suggest testing ursodeoxycholic acid with other agents such as low-molecular-weight heparin.",
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10374685")])

    return S("after:Radiation-Induced_Liver_Disease_(RILD)", "Preventing radiation-induced liver injury: randomised trials", [seid, damm],
             intro="Both trials are small and come from one centre; no larger randomised trial of RILD prevention was found.")


def pages():
    sections = [
        _top(),
        _prevention(),
        # after:Normal_Liver_Tolerance -- reverse of reading order (pooled, ASTRO, UK, DEGRO)
        _degro(), _uk(), _astro(), _pooled(),
        # after:Hepatocellular_Carcinoma_Tolerance -- reverse of reading order (trials, then meta-analyses)
        _metas(), _rcts(),
        _tace(),
    ]
    return [(P,
             "Liver toxicity: QUANTEC, HyTEC and PENTEC liver reports; ASTRO 2022, UK SABR 2022 and DEGRO 2024 guidance; "
             "hepatic toxicity in randomised HCC trials (NRG/RTOG 1112, STEREO, Xi 2025, Kim proton vs RFA, Comito, NRG-GI003); "
             "SBRT meta-analyses (Rim, Long, Petrelli); TACE plus RT (START, TACERTE, Cochrane, Huo and Eslick); "
             "RILD prevention trials (Seidensticker 2014, Damm 2023)",
             sections)]
