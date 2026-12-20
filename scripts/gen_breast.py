#!/usr/bin/env python3
"""Write the NeoRO update files for the breast chapter (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the December 2026
research session (notes per topic). Run: python3 scripts/gen_breast.py, then python3 scripts/build_site.py.
"""
import json
import os

import breast_common as bc
from neoro_lib import ROOT, write
import gen_breast_a, gen_breast_b, gen_breast_c, gen_breast_i, gen_breast_d, gen_breast_e, gen_breast_f, gen_breast_g, gen_breast_h, gen_breast_j, gen_breast_x  # noqa: F401


def main():
    for page, r in sorted(bc.REG.items()):
        top = [s for s in r["sections"] if 'data-place="top"' in s.split(">", 1)[0]]
        rest = [s for s in r["sections"] if s not in top]
        # the builder inserts each box straight after its heading, so boxes for one heading are written in reverse
        write(page, "; ".join(r["summary"]), bc.D, top + rest[::-1])
    if bc.REFS:
        f = os.path.join(ROOT, "data", "refs_breast.json")
        json.dump(bc.REFS, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(len(bc.REFS), "references without a PubMed ID written to data/refs_breast.json")


if __name__ == "__main__":
    main()
