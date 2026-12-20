"""Navigation boxes for the breast chapter (December 2026): the chapter page, Randomized and RT technique.

These boxes only point to the NeoRO update boxes written by gen_breast_a.py to gen_breast_g.py; they add no new figures.
"""
from neoro_lib import HTML, wiki
from breast_common import add

L = wiki

INDEX = HTML("top", (
    "<h3>NeoRO updates to the breast chapter (December 2026)</h3>"
    "<p>Green boxes add phase III trials and meta-analyses published after the wikibook's text; orange boxes add guideline "
    "recommendations. Every figure was read at the source linked in its box. Pages updated:</p><ul>"
    "<li><b>Early breast cancer:</b> " + L("Breast/Early_breast/BCT", "Breast conserving therapy") + " (hypofractionation, "
    "5-fraction RT, boost, omission of RT in older women), " + L("Breast/Early_breast/BCT/RT_in_BCT", "RT in BCT") + ", "
    + L("Breast/Partial_breast_irradiation", "Partial breast irradiation") + "</li>"
    "<li><b>Nodes and mastectomy:</b> " + L("Breast/Regional_Lymphatics", "Regional lymphatics") + " (axillary surgery trials, "
    "nodal RT), " + L("Breast/Post_mastectomy", "Post mastectomy") + " (SUPREMO, hypofractionated PMRT, RT with reconstruction), "
    + L("Breast/Neoadjuvant_chemotherapy", "Neoadjuvant chemotherapy") + "</li>"
    "<li><b>DCIS and other:</b> " + L("Breast/DCIS", "DCIS") + ", " + L("Breast/Prevention", "Prevention") + ", "
    + L("Breast/LCIS", "LCIS") + ", " + L("Breast/Inflammatory", "Inflammatory") + ", " + L("Breast/Phyllodes", "Phyllodes")
    + ", " + L("Breast/Male_breast_cancer", "Male breast cancer") + ", " + L("Breast/Occult", "Occult primary") + ", "
    + L("Breast/Pregnancy", "Pregnancy") + "</li>"
    "<li><b>Advanced disease:</b> " + L("Breast/Metastatic", "Metastatic") + " (surgery of the primary, oligometastases, bone), "
    + L("Breast/Recurrence", "Recurrence") + "</li>"
    "<li><b>Systemic therapy:</b> " + L("Breast/Breast_chemotherapy", "Breast chemotherapy") + ", "
    + L("Breast/Breast_hormonal_therapy", "Breast hormonal therapy") + " (landmark trials since about 2015, not every trial)</li>"
    "<li><b>Trial lists and guidelines:</b> " + L("Breast/Randomized", "Randomized") + ", " + L("Breast/RT_technique", "RT technique")
    + ", " + L("Breast/Guidelines", "Guidelines") + "</li></ul>"
    "<p>Not yet updated: Staging, Breast overview, NSABP trials, Pagets, Benign, Van Nuys. Technique trials (prone, breath hold, "
    "skin care) and proton trials are still to be researched.</p>"))

RAND = HTML("top", (
    "<h3>NeoRO updates on this page (December 2026)</h3>"
    "<p>Short boxes under the headings below list newer randomised trials and meta-analyses, mostly as pointers to the page "
    "that holds the full entry: " + L("Breast/Early_breast/BCT", "Breast conserving therapy") + ", "
    + L("Breast/Partial_breast_irradiation", "Partial breast irradiation") + ", " + L("Breast/Regional_Lymphatics", "Regional lymphatics")
    + ", " + L("Breast/Post_mastectomy", "Post mastectomy") + ", " + L("Breast/DCIS", "DCIS") + ", "
    + L("Breast/Metastatic", "Metastatic") + ", " + L("Breast/Recurrence", "Recurrence") + " and "
    + L("Breast/Breast_hormonal_therapy", "Breast hormonal therapy") + ".</p>"))

TECH = HTML("top", (
    "<h3>NeoRO updates on this page (December 2026)</h3>"
    "<p>Orange boxes below add guideline recommendations on target volumes and technique, and short green boxes point to "
    "trials of RT with breast reconstruction and internal mammary node RT on " + L("Breast/Post_mastectomy", "Post mastectomy")
    + " and " + L("Breast/Regional_Lymphatics", "Regional lymphatics") + ". Randomised trials of technique (prone position, "
    "breath hold, skin care) and of protons have not yet been added.</p>"))

add("Breast", "Chapter guide to the December 2026 breast updates", INDEX)
add("Breast/Randomized", "", RAND)
add("Breast/RT_technique", "", TECH)
