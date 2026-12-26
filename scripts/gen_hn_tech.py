#!/usr/bin/env python3
"""NeoRO update files for head and neck technique, supportive care and toxicity (December 2026).

Merges the topic modules hn_tech_fraction (altered fractionation, hypoxia), hn_tech_technique (RT technique, anatomy and
contouring), hn_tech_particle (protons, carbon ions, neutrons, brachytherapy), hn_tech_xerostomia, hn_tech_mucositis
(mucositis, candidiasis, dermatitis, pain), hn_tech_dysphagia (swallowing, larynx, feeding, trismus, late effects),
hn_tech_orn (osteoradionecrosis, carotid artery) and hn_tech_organs (ear, thyroid, brachial plexus, lacrimal gland, facial
nerve, otalgia), and writes one update file per page. Each page starts with its main findings and a list of its boxes; a box
lists the figures in the original text that differ from their source; Toxicity/Head_&_Neck gets a table of the published dose limits.

Every number was read at the source linked in its entry's "Read at" line on 26 December 2026.
Boxes sharing an "after:" anchor are written in reverse here, because the builder puts each one straight after its anchor.
Run: cd scripts && python3 gen_hn_tech.py
"""
import re
from collections import OrderedDict

from neoro_lib import HTML, a, wiki, write
from hn_tech_common import D, dump_refs
import hn_tech_fraction as Fr
import hn_tech_technique as Te
import hn_tech_particle as Pa
import hn_tech_xerostomia as Xe
import hn_tech_mucositis as Mu
import hn_tech_dysphagia as Dy
import hn_tech_orn as Orn
import hn_tech_organs as Og

MODULES = [Fr, Te, Pa, Xe, Mu, Dy, Orn, Og]
HN = "Head_&_Neck/"
T = "Toxicity/"
SC = "HN-supportive_care"


def pub(pmid, label="PubMed"):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


# Main findings per page: every figure here is taken from an entry on the same page.
KEY = {
    HN + "Altered_Fractionation": [
        "<b>Short course:</b> in the IAEA HYPNO trial (792 patients), 55 Gy in 20 fractions was non-inferior to 66 Gy in 33 fractions given 6 a week, for locoregional control and for late grade 3 or higher events. The control arm was itself accelerated.",
        "<b>Hyperfractionation:</b> the only altered schedule with a survival gain in MARCH 2017 (HR 0.83, 8.1% at 5 years).",
        "<b>With chemotherapy:</b> neither acceleration nor a higher dose improved outcome in RTOG 0129, GORTEC 2004-01, ART DECO or ARTSCAN III.",
    ],
    HN + "Hypoxia": [
        "<b>Nimorazole:</b> NIMRAD was negative. EORTC 1219, closed early at 194 of 640 patients, had less locoregional failure with nimorazole added to chemoradiotherapy (20.7% vs 33.8%) and no survival gain.",
        "<b>Erythropoietin:</b> DAHANCA 10 found harm from darbepoetin (locoregional failure HR 1.53).",
        "<b>Transfusion:</b> no benefit in the pooled DAHANCA 5 and 7 trials (1166 patients).",
    ],
    HN + "RT_Technique": [
        "<b>Elective neck dose:</b> two randomised trials found the same recurrence rate in electively irradiated nodes with 40-43 Gy as with 50 Gy (UPGRADE-RT: 4.9% vs 4.3% at 2 years).",
        "<b>Dose escalation:</b> higher dose to the whole tumour or to the PET-avid part did not improve control in the phase III trials.",
        "<b>Swallowing:</b> in DARS, sparing the constrictors gave a better swallowing score at 12 months (77.7 vs 70.6, p=0.037).",
        "<b>Adaptive radiotherapy:</b> weekly (ARTIX) and daily (DARTBOARD) replanning did not meet their xerostomia endpoints.",
    ],
    HN + "Anatomy": [
        "<b>Guidelines:</b> the table below links the international contouring guidelines for the primary tumour, the nodal levels and the organs at risk.",
        "<b>GTV-CTV margin:</b> the 5 mm margin rests on non-randomised series.",
    ],
    HN + "Protons": [
        "<b>Two phase III trials in oropharyngeal cancer, both in the Lancet in 2026, point in different directions.</b> In the American trial (440 patients) protons were non-inferior for progression-free survival (HR 0.88), with better overall survival (HR 0.58, 0.34-0.99), but 33% of patients assigned to IMRT had protons. In the British TORPEdO trial (205 patients) neither 12-month primary endpoint differed.",
        "<b>Osteoradionecrosis:</b> one large cohort had more after protons than after IMRT (6.36% vs 2.69% at 3 years).",
        "<b>Carbon ions:</b> no randomised trial has reported in head and neck cancer.",
    ],
    HN + "Neutrons": [
        "<b>Fast neutrons:</b> the older randomised trials missing from the original page are added. None of them confirmed the gain in local control of the first Hammersmith trial.",
        "<b>Boron neutron capture therapy:</b> single-arm trials and series only.",
    ],
    HN + "Brachytherapy": [
        "<b>Oropharynx:</b> in a randomised trial from Tata Memorial, a brachytherapy boost lowered 6-month xerostomia from 44% to 14%.",
        "<b>Oral cavity, lip, nasal vestibule:</b> no randomised comparison with surgery or external beam exists.",
    ],
    SC: [
        "<b>Dry mouth:</b> the large trial of acupuncture was better than standard oral care, but not than sham after adjustment. The 120-patient stem cell trial did not improve saliva flow over placebo.",
        "<b>Feeding tubes:</b> the two recent phase III trials of prophylactic tubes closed early and showed no benefit.",
        "<b>Skin:</b> topical steroid lowered grade 3 dermatitis in TOPICS (13.9% vs 25.5%), although the trial missed its grade 2 endpoint.",
        "<b>Trismus:</b> most trials found no clear benefit from exercises for every patient during radiotherapy.",
    ],
    "Supportive_care/Oral_mucositis": [
        "<b>Photobiomodulation:</b> pooled over 30 trials, severe mucositis was about halved (RR 0.46), with very low to low certainty.",
        "<b>Avasopasem (ROMAN):</b> severe mucositis 54% vs 64%; the FDA did not approve it in 2023.",
        "<b>Pain:</b> doxepin and lidocaine mouthwashes beat placebo in a phase III trial, by less than the smallest difference the trial called important.",
        "<b>Guideline:</b> MASCC/ISOO 2020 replaces the 2004 version cited in the original.",
    ],
    T + "Mucositis": [
        "<b>Dose:</b> published limits for the oral cavity come from small single-centre series and disagree with each other.",
        "<b>Technique:</b> in a randomised phase II trial of one-sided postoperative radiotherapy, protons lowered grade 2 or higher mucositis (7.4% vs 22.7%).",
    ],
    T + "Parotid": [
        "<b>IMRT:</b> it about halved late grade 2 or higher xerostomia in 7 randomised trials (RR 0.44).",
        "<b>Beyond parotid sparing:</b> stem-cell-region sparing and adaptive radiotherapy missed their primary endpoints in randomised trials.",
        "<b>Submandibular gland:</b> no randomised trial of sparing it with radiotherapy planning; the 39 Gy mean dose comes from flow measurements.",
    ],
    T + "Dysphagia": [
        "<b>Constrictor sparing:</b> DARS is the phase III trial behind the 50 Gy mean dose limit.",
        "<b>Swallowing therapy:</b> in PRO-ACTIVE (952 patients, congress report) starting before radiotherapy or adding exercises did not shorten feeding-tube use.",
        "<b>Late neuropathy:</b> palsy of the lower cranial nerves keeps rising after oropharyngeal radiotherapy: 2.4%, 6.1% and 9.8% at 5, 10 and 15 years.",
    ],
    T + "Larynx": [
        "<b>Dose:</b> QUANTEC gives a mean of 44 Gy or less and V50 of 27% or less to limit oedema. No randomised trial has tested a laryngeal dose limit.",
    ],
    T + "General_H&N": [
        "<b>Late effects:</b> this page now has long-term toxicity from the randomised trials, deaths from other causes, lymphoedema, fibrosis and survivorship guidelines.",
    ],
    T + "Osteoradionecrosis": [
        "<b>Mandible dose:</b> intermediate doses matter, not only the hot spot. Models put the risk under 5% with D30% under 42 Gy (35 Gy after extractions).",
        "<b>Hyperbaric oxygen:</b> the pooled Danish and Dutch trials had healing in 70% vs 51%, not significant. The 2024 ISOO-MASCC-ASCO guideline does not recommend it routinely before extractions.",
        "<b>Pentoxifylline, tocopherol, clodronate:</b> no randomised result has been published in osteoradionecrosis of the jaw.",
    ],
    T + "Carotid_artery": [
        "<b>Stroke:</b> most pooled comparisons of radiotherapy with surgery give a hazard ratio of 1.3 to 1.7.",
        "<b>Dose:</b> two dosimetric cohorts point to the carotid volume receiving 10 Gy or more.",
        "<b>Screening:</b> the guidelines disagree with each other; the box below sets them side by side.",
    ],
    T + "Inner_Ear": [
        "<b>Cochlear sparing:</b> COSTAR, the only randomised trial found, lowered the cochlear dose (56.2 to 35.7 Gy) but not hearing loss at 12 months.",
        "<b>Cisplatin:</b> weekly dosing harmed hearing less than 3-weekly dosing in the randomised trials.",
        "<b>Sodium thiosulfate:</b> intravenous treatment is proven in children only.",
    ],
    T + "Thyroid": [
        "<b>Thyroid sparing:</b> the only randomised trial found used V40 at or below 85%: subclinical hypothyroidism 19.6% vs 41.3%.",
        "<b>Volume:</b> sparing at least 10 cm3 from 60 Gy went with a 5-year risk of 14.7% vs 38.2%.",
    ],
    T + "Brachial_Plexus": [
        "<b>Dose:</b> limits of 60-66 Gy fit the published data, with a relative risk of 1.11 for each extra Gy.",
        "<b>Reirradiation:</b> the risk rises above a cumulative maximum of 103 Gy (EQD2).",
    ],
    T + "Lacrimal": [
        "<b>Limit:</b> EPTN and DAHANCA give a mean dose of 25 Gy. The modelled risk of severe dry eye is 5% at 34 Gy.",
    ],
    T + "Facial_nerve": ["<b>Radiosurgery of vestibular schwannoma:</b> facial nerve function was preserved in 96.5% at 13 Gy or less."],
    T + "Otalgia": ["<b>Prognosis:</b> ear pain before radical radiotherapy for oropharyngeal cancer went with lower local control in a prospective series (49% vs 74%)."],
}

# Figures in the original text that differ from the paper they cite. The original text is left as it is.
CORR = {
    HN + "Hypoxia": [
        "RTOG 99-03: the text gives OS as 52% vs 47%. That is locoregional progression-free survival at 3 years; OS was 57% vs 56%. The overview says this trial showed worse outcomes with erythropoietin, but no difference was significant. Source: " + pub(17716826) + ".",
        "RTOG 79-15: the text gives 206 patients; the abstract gives 306. Source: " + pub(3301758) + ".",
        "RTOG 85-27, anaemia analysis: the text gives a normal haemoglobin in 46%; the abstract gives 35.9% (162 of 451). Source: " + pub(9869231) + ".",
    ],
    HN + "Altered_Fractionation": [
        "Brizel 1998: the text lists a survival gain of 21%. The difference (55% vs 34% at 3 years) was not significant (p=0.07). Source: " + pub(9632446) + ".",
        "GORTEC 99-02, editorial comment: RTOG 0129 is said to have used carboplatin; it used cisplatin. Source: " + pub(25366680) + ".",
        "CHART: the conventional arm is written once as 66/22; it was 66 Gy in 33 fractions. Source: " + pub(9288840) + ".",
        "RTOG 90-03: local failure of \"375\" in the concomitant boost arm is a typing error. The abstract does not give the figure.",
    ],
    HN + "Anatomy": [
        "Nodes in the supraclavicular (Ho's) triangle are said to be N3 in nasopharyngeal cancer. Since the TNM 8th edition the criterion is extension below the caudal border of the cricoid cartilage. Source: " + pub(26588425) + ".",
        "Washington University 2003: the text gives 165 patients; 126 were analysed. Source: " + pub(12527043) + ".",
    ],
    HN + "RT_Technique": [
        "Brisbane 2008: the regional control figures apply to the 108 of 117 patients with a complete response at the primary site, not to all patients. Source: " + pub(19032396) + ".",
    ],
    HN + "Protons": [
        "MAASTRO 2010: the text gives higher local control of sinonasal tumours (88% vs 66%) for carbon ions. The abstract gives this result for protons. Source: " + pub(20817407) + ".",
        "Lawrence Berkeley Laboratory 1994: the text gives 233 patients; the abstract gives 223. Source: " + pub(8040010) + ".",
    ],
    SC: [
        "Cevimeline (PRT 003 and 004): the text says stimulated salivary flow improved. It was unstimulated flow; stimulated flow did not differ. Source: " + pub(17379432) + ".",
        "Loramyc (Bensadoun 2007): the heading says placebo vs prophylactic miconazole. The trial compared a miconazole tablet with a miconazole gel as treatment, with no placebo. Source: " + pub(18044772) + ".",
        "Fluconazole (Corvo 2008): the radiotherapy durations are swapped. The abstract gives 43.5 days with fluconazole and 39.9 days with placebo. Source: " + pub(18419630) + ".",
        "Prophylactic PEG (Silander 2012): the text says weight loss did not differ significantly; the abstract says it was significantly less with the prophylactic tube. The full paper was not read. Source: " + pub(21374756) + ".",
    ],
    "Supportive_care/Oral_mucositis": [
        "Iseganan: the text mentions some benefit for nausea. Nausea was more frequent with iseganan (51% vs 42% with placebo and 46% with standard care). Source: " + pub(14967419) + ".",
    ],
    T + "Parotid": [
        "Hofmann 1990: the text says the amylase rise was dose-dependent; the PubMed abstract says dose-independent. This may be a translation slip in the abstract, since the other papers here support a dose effect. Source: " + pub(1700482) + ".",
        "Li 2007: recovery of stimulated flow is given for a mean dose under 24 Gy; the abstract gives under 25 Gy. Source: " + pub(17141973) + ".",
        "Royal Marsden 2007: onset after 3 months is given as 11%; the abstract gives 12%, and chronic toxicity in 21% at 12 months. Source: " + pub(17305259) + ".",
    ],
    T + "Dysphagia": ["The MD Anderson entry is labelled 2012; the paper appeared in 2010. Source: " + pub(20646872) + "."],
    T + "Carotid_artery": [
        "Prince of Wales Hospital 2001: 71 is the number of patients, not of arteries. Stenosis above 50% is given as 51%, which adds up overlapping groups; it was found in the common or internal carotid in 21 of 71 (30%). Source: " + pub(11745291) + ".",
        "Fort Lewis 2004 is called retrospective; the abstract describes prospective screening. Source: " + pub(15135672) + ".",
        "Marseille 2000: the neurological deficit was temporary, not the occlusion. Source: " + pub(11143266) + ".",
        "Mayo Clinic 2005: the abstract also reports a stroke from carotid occlusion in 1 of 49 patients with meningioma. Source: " + pub(16029803) + ".",
    ],
    T + "Inner_Ear": [
        "Michigan 2005: a hearing loss of about 210 dB is not possible. The PubMed abstract prints the same figure; QUANTEC reports the study as shifts of more than 10 dB. Source: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3319461/", "QUANTEC 2010") + ".",
        "Utah 2009 is called retrospective; the abstract calls it prospective. Source: " + pub(18707819) + ".",
        "University of Florida 2007: the 3% vs 37% risk applies to doses under and over 60.5 Gy at 5 and 10 years. The 30% vs 18% comparison is adjuvant chemotherapy vs none. Source: " + pub(17236969) + ".",
    ],
    T + "Thyroid": [
        "MD Anderson 2008: HR 1.21 compares all breast cancer patients, irradiated or not, with cancer-free controls. Radiotherapy itself made no difference (14% at 5 years in every group). Source: " + pub(18213620) + ".",
    ],
    T + "Otalgia": [
        "The list of nerves leaves out the glossopharyngeal nerve (CN IX), and the cervical nerves concerned are C2 and C3. \"CV\" stands for CN. Source: " + pub(19797791) + ".",
    ],
}

# Toxicity/Head_&_Neck: order and headings of the dose table; the first pattern found in the organ name decides the group.
GROUPS = [
    ("Salivary glands", r"parotid|submandibular|tubarial|minor saliv", T + "Parotid"),
    ("Oral cavity, mucosa and skin", r"oral|mucosa|skin|anterior mandible|gross tumour", T + "Mucositis"),
    ("Swallowing structures", r"constrictor|oesophag|geniohyoid", T + "Dysphagia"),
    ("Larynx", r"larynx", T + "Larynx"),
    ("Chewing muscles (trismus)", r"chewing|masseter|pterygoid", SC),
    ("Mandible (osteoradionecrosis)", r"mandible|jaw|bone", T + "Osteoradionecrosis"),
    ("Carotid artery", r"carotid", T + "Carotid_artery"),
    ("Ear", r"cochlea|middle ear", T + "Inner_Ear"),
    ("Thyroid", r"thyroid", T + "Thyroid"),
    ("Brachial plexus", r"plexus", T + "Brachial_Plexus"),
    ("Lacrimal gland and eye", r"lacrimal|cornea|lens|retina|optic", T + "Lacrimal"),
    ("Facial nerve", r"facial", T + "Facial_nerve"),
]


def cap(x):
    return x[:1].upper() + x[1:]


def dose_table():
    rows = OrderedDict((g[0], []) for g in GROUPS)
    seen = set()
    for m in MODULES:
        for organ, end, limit, src in m.CONSTRAINTS:
            for g, pat, _ in GROUPS:
                if re.search(pat, organ, re.I):
                    if (m is Te and "constrictor" in organ) or (m is Te and "haryngeal mucosa" in organ):
                        break   # the same limits are listed by hn_tech_dysphagia and hn_tech_mucositis
                    key = (organ, end, limit)
                    if key not in seen:
                        seen.add(key)
                        rows[g].append(f"<tr><td>{cap(organ)}</td><td>{cap(end)}</td><td>{cap(limit)}</td><td>{src}</td></tr>")
                    break
            else:
                raise SystemExit(f"no group for {organ}")
    out = []
    for g, _, page in GROUPS:
        if rows[g]:
            out.append(f'<tr><th colspan="4">{wiki(page, g)}</th></tr>' + "".join(rows[g]))
    return HTML("top", "<h4>Published dose limits and dose-response figures for head and neck organs</h4>"
                "<p>Conventional fractionation unless stated. Most come from cohort studies and prediction models; only the constrictor limit (DARS) and the "
                "thyroid V40 limit (Xu 2023) were tested in a randomised trial. Each organ's page gives the population and the limits of the data.</p>"
                '<table class="wikitable"><tr><th>Structure</th><th>Endpoint</th><th>Dose and risk</th><th>Source</th></tr>' + "".join(out) + "</table>")


PAGE_LABEL = OrderedDict([
    (T + "General_H&N", "General late toxicity, lymphoedema, fibrosis, survivorship"), (T + "Lacrimal", "Lacrimal gland"),
    (T + "Mucositis", "Mucositis"), (T + "Parotid", "Parotid and xerostomia"), (T + "Dysphagia", "Dysphagia"),
    (T + "Larynx", "Larynx"), (T + "Carotid_artery", "Carotid artery"), (T + "Osteoradionecrosis", "Osteoradionecrosis"),
    (T + "Inner_Ear", "Inner ear"), (T + "Otalgia", "Otalgia"), (T + "Facial_nerve", "Facial nerve"), (T + "Thyroid", "Hypothyroidism"),
    (T + "Brachial_Plexus", "Brachial plexus"), (SC, "Supportive care"), ("Supportive_care/Oral_mucositis", "Oral mucositis, prevention and treatment"),
])


def place_of(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def heading_of(sec):
    m = re.search(r"<h4[^>]*>(.*?)</h4>", sec, re.S) or re.search(r'data-label="([^"]+)"', sec)
    return re.sub("<[^>]+>", "", m.group(1)).strip()


def collect():
    pages, names = OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, sec in m.BOXES:
            pages.setdefault(page, []).append(sec)
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))
    return pages, names


def order(page, secs):
    """Boxes in reading order: top first, then by the order of the headings on the page."""
    raw = open(f"../original/html/{page}.html", encoding="utf-8").read()
    pos = lambda s: -1 if place_of(s) == "top" else raw.index(f'id="{place_of(s)[6:]}"')
    return sorted(secs, key=pos)


def main():
    pages, names = collect()
    for page, secs in pages.items():
        secs = order(page, secs)
        links = []
        for i, sec in enumerate(secs):
            h = heading_of(sec)
            links.append(f'<li><a href="#neoro-{i}">{h}</a></li>')
            secs[i] = re.sub(r"(<section[^>]*>\n?)", rf'\1<a id="neoro-{i}"></a>', sec, count=1)
        first = HTML("top", "<h4>Updated in December 2026: main points</h4><ul>" + "".join(f"<li>{k}</li>" for k in KEY[page]) + "</ul>"
                     + ("<p>Added boxes on this page:</p><ul>" + "".join(links) + "</ul>" if len(links) > 1 else ""))
        groups = OrderedDict([("top", [first])])
        for sec in secs:
            groups.setdefault(place_of(sec), []).append(sec)
        if page in CORR:
            groups["top"].append(HTML("top", "<h4>Points in the original text that differ from their source</h4><p>The original wikibook text is left as it is. "
                                      "Checked on 26 December 2026:</p><ul>" + "".join(f"<li>{c}</li>" for c in CORR[page]) + "</ul>"))
        out = [x for k, g in groups.items() for x in (g if k == "top" else reversed(g))]
        write(page, "Added evidence: " + "; ".join(names[page]) + ".", D, out)

    idx = HTML("top", "<h4>Updated in December 2026</h4><p>Randomised trials, meta-analyses, dose-response data and current guidelines are in marked boxes on these pages:</p><ul>"
               + "".join(f"<li>{wiki(p, l)}</li>" for p, l in PAGE_LABEL.items()) + "</ul>")
    write(T + "Head_&_Neck", "Table of published dose limits for head and neck organs; links to the updated toxicity and supportive care pages.", D, [idx, dose_table()])
    dump_refs()


if __name__ == "__main__":
    main()
