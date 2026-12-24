#!/usr/bin/env python3
"""Write the Toxicity section updates of December 2026: second malignancies (tox_second), spinal cord
(tox_spine), hypothalamic-pituitary axis (tox_cns), liver (tox_liver), small bowel and rectum (tox_bowel).

Toxicity/Brain and Toxicity/Brainstem are written by gen_cns_benign.py, which adds the boxes from tox_cns.
Run gen_cns_benign.py first, then this script, so data/refs_toxicity.json holds every queued reference.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neoro_lib import write  # noqa: E402
import tox_common  # noqa: E402
import tox_second, tox_spine, tox_cns, tox_liver, tox_bowel  # noqa: E402,E401

for mod in (tox_second, tox_spine, tox_cns, tox_liver, tox_bowel):
    for path, summary, sections in mod.pages():
        write(path, summary, tox_common.D, sections)
# Brain and Brainstem boxes queue their references too (written by gen_cns_benign.py).
_ = tox_cns.BRAIN_SECTIONS, tox_cns.BRAINSTEM_SECTIONS
tox_common.dump_refs()
