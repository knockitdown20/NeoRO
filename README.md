# NeoRO

NeoRO is a copy of the [Radiation Oncology](https://en.wikibooks.org/wiki/Radiation_Oncology) wikibook, published as a website with GitHub Pages.

At this stage it is an **unmodified copy**. Updates to bring chapters in line with current evidence will come later, and each change will be marked.

## What is in this repository

- `original/` – the copy, made through the Wikibooks API:
  - `wikitext/` – each page's source text exactly as stored on Wikibooks
  - `html/` – each page's body as rendered by Wikibooks
  - `pages.json` – every page with its page id, revision id, revision date and size
  - `redirects.json`, `images.json`, `contributors.json`, `FETCH_INFO.json`
- `scripts/fetch_book.py` – downloads the copy (run by GitHub Actions)
- `scripts/build_site.py` – turns the copy into the website in `site/`
- `updates/` – NeoRO's additions, one file per updated page, inserted into the page as marked boxes
- `assets/` – NeoRO's own figures, copied into `site/assets/`; an update file shows one with `src="asset:<file name>"`
- `scripts/neoro_lib.py`, `scripts/gen_cns_glioma.py`, `scripts/gen_cns_other.py`, `scripts/gen_cns_pcnsl.py`, `scripts/gen_cns_brainmets.py`, `scripts/gen_cns_spine.py`, `scripts/gen_cns_paeds.py`, `scripts/gen_cns_benign.py` – write the CNS update files
- `scripts/gen_breast.py` with `scripts/breast_common.py` and `scripts/gen_breast_a.py` to `gen_breast_x.py` – write the breast update files (one module per topic); `scripts/check_breast.py` checks each module's pages and heading ids
- `neoro_pages/` – NeoRO's own pages for subsections the wikibook lacks (for example Palliation/Oligometastases). Each file starts with `<!-- title: ... -->`, `<!-- summary: ... -->` and `<!-- updated: ... -->`; the builder adds them to the page tree, the section's page list and the Updates page, with a notice that NeoRO wrote them
- `scripts/gen_pall_bone.py`, `gen_pall_thoracic.py`, `gen_pall_pelvic.py`, `gen_pall_general.py`, `gen_pall_lepto.py`, `gen_pall_newtopics.py` (with `gen_cns_spine.py` and `gen_cns_brainmets.py` for the spine and brain pages) – write the palliative section updates and NeoRO pages (December 2026); `scripts/check_updates.py <page path> ...` checks update files and NeoRO pages without building the site
- `scripts/gen_thorax_early_inop.py`, `gen_thorax_resectable.py`, `gen_thorax_la_unres.py`, `gen_thorax_nsclc_misc.py`, `gen_thorax_sclc.py`, `gen_thorax_esophagus.py`, `gen_thorax_other.py` – write the Thorax section updates (NSCLC, SCLC, oesophagus, mesothelioma, thymic tumours, thoracic anatomy) and the NeoRO page Carcinoid/Lung (December 2026)
- `scripts/gen_rectum.py` with `scripts/rectum_common.py` and the topic modules `rectum_a_schedules.py`, `rectum_b_tnt.py`, `rectum_c_organ.py`, `rectum_d_surgery.py`, `rectum_e_guidelines.py` – write the Rectum chapter updates (December 2026); `.github/workflows/pmids_rectum.yml` looks up PubMed IDs for its references
- `scripts/gen_anal.py` with `scripts/anal_common.py` and the topic modules `anal_a_crt.py`, `anal_b_rt.py`, `anal_c_adv.py`, `anal_d_guidelines.py` – write the Anal canal chapter updates (December 2026); `.github/workflows/pmids_anal.yml` looks up PubMed IDs for its references
- `scripts/esophagus_more.py` – second pass of the Esophagus chapter (December 2026): further trials, meta-analyses and guideline boxes, imported by `gen_thorax_esophagus.py`; `.github/workflows/pmids_esophagus.yml` looks up PubMed IDs for its references (`data/refs_esophagus.json`)
- `scripts/gen_stomach.py` with `scripts/stomach_common.py` and the topic modules `stomach_a_surgery.py`, `stomach_b_periop.py`, `stomach_c_rt.py`, `stomach_d_guidelines.py`, `stomach_e_advanced.py`, `stomach_f_gaps.py` – write the Stomach chapter updates and the NeoRO page Stomach/Guidelines (December 2026); `.github/workflows/pmids_stomach.yml` looks up PubMed IDs for its references
- `scripts/gen_toxicity.py` with `scripts/tox_common.py` and the topic modules `tox_second.py` (second malignancies), `tox_cns.py` (brain, brainstem, hypothalamic-pituitary axis; its brain and brainstem boxes are written by `gen_cns_benign.py`), `tox_spine.py` (spinal cord), `tox_liver.py`, `tox_bowel.py` (small bowel and rectum) – write the Toxicity section updates (December 2026); `.github/workflows/pmids_toxicity.yml` looks up PubMed IDs for their references
- `.github/workflows/publish.yml` – copies the book if no copy is saved yet, then builds and publishes the site. Run it by hand with **refetch** ticked to take a fresh copy.

## License and credit

The text comes from the Radiation Oncology wikibook by its contributors on Wikibooks and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This copy, including any changes made to it, is shared under the same license. Every page on the site links to the exact Wikibooks revision it was copied from and to that page's history. The site's credits page lists the contributors to each page.

Pictures are not copied into this repository. They are shown from Wikimedia Commons and Wikibooks, each under its own license.

NeoRO is for education. It is not medical advice.
