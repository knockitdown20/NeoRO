# NeoRO

NeoRO is a copy of the [Radiation Oncology](https://en.wikibooks.org/wiki/Radiation_Oncology) wikibook, published as a website with GitHub Pages.

NeoRO adds newer evidence and guideline recommendations in marked boxes, has some pages of its own, and its owner can edit any page on the site itself. Edited pages say so at the top, and every page links to the wikibook revision it came from.

## What is in this repository

- `original/` – the copy, made through the Wikibooks API:
  - `wikitext/` – each page's source text exactly as stored on Wikibooks
  - `html/` – each page's body as rendered by Wikibooks
  - `pages.json` – every page with its page id, revision id, revision date and size
  - `redirects.json`, `images.json`, `contributors.json`, `FETCH_INFO.json`
- `scripts/fetch_book.py` – downloads the copy (run by GitHub Actions)
- `scripts/build_site.py` – turns the copy into the website in `site/`
- `editor/` – the in-page editor, copied into `site/editor/`. `loader.js` is on every page and does nothing unless the browser holds an editing key; `edit.html` on the site is the set-up page
- `edits/` – edits made on the site, one JSON file per page (written by the editor, see below)
- `scripts/page_edits.py` – merges `edits/` into the pages at build time; `scripts/check_edits.py [path]` lists the edits and any clash with the sources
- `updates/` – NeoRO's additions, one file per updated page, inserted into the page as marked boxes
- `assets/` – NeoRO's own figures, copied into `site/assets/`; an update file shows one with `src="asset:<file name>"`
- `figures/` – slide figures, one file per page, in the same format as `updates/` and merged with it at build time. Kept apart because the generator scripts rewrite `updates/`; edit these files by hand. Added December 2026 from the RadOncTalks slides of Ria Mulherkar Kraft, MD (pictures in `assets/radonctalks/`)
- `scripts/neoro_lib.py`, `scripts/gen_cns_glioma.py`, `scripts/gen_cns_other.py`, `scripts/gen_cns_pcnsl.py`, `scripts/gen_cns_brainmets.py`, `scripts/gen_cns_spine.py`, `scripts/gen_cns_paeds.py`, `scripts/gen_cns_benign.py` – write the CNS update files
- `scripts/gen_breast.py` with `scripts/breast_common.py` and `scripts/gen_breast_a.py` to `gen_breast_x.py` – write the breast update files (one module per topic); `scripts/check_breast.py` checks each module's pages and heading ids
- `neoro_pages/` – NeoRO's own pages for subsections the wikibook lacks (for example Palliation/Oligometastases). Each file starts with `<!-- title: ... -->`, `<!-- summary: ... -->` and `<!-- updated: ... -->`; the builder adds them to the page tree, the section's page list and the Updates page, with a notice that NeoRO wrote them
- `scripts/gen_pall_bone.py`, `gen_pall_thoracic.py`, `gen_pall_pelvic.py`, `gen_pall_general.py`, `gen_pall_lepto.py`, `gen_pall_newtopics.py` (with `gen_cns_spine.py` and `gen_cns_brainmets.py` for the spine and brain pages) – write the palliative section updates and NeoRO pages (December 2026); `scripts/check_updates.py <page path> ...` checks update files and NeoRO pages without building the site
- `scripts/gen_thorax_early_inop.py`, `gen_thorax_resectable.py`, `gen_thorax_la_unres.py`, `gen_thorax_nsclc_misc.py`, `gen_thorax_sclc.py`, `gen_thorax_esophagus.py`, `gen_thorax_other.py` – write the Thorax section updates (NSCLC, SCLC, oesophagus, mesothelioma, thymic tumours, thoracic anatomy) and the NeoRO page Carcinoid/Lung (December 2026)
- `scripts/gen_rectum.py` with `scripts/rectum_common.py` and the topic modules `rectum_a_schedules.py`, `rectum_b_tnt.py`, `rectum_c_organ.py`, `rectum_d_surgery.py`, `rectum_e_guidelines.py` – write the Rectum chapter updates (December 2026); `.github/workflows/pmids_rectum.yml` looks up PubMed IDs for its references
- `scripts/gen_anal.py` with `scripts/anal_common.py` and the topic modules `anal_a_crt.py`, `anal_b_rt.py`, `anal_c_adv.py`, `anal_d_guidelines.py` – write the Anal canal chapter updates (December 2026); `.github/workflows/pmids_anal.yml` looks up PubMed IDs for its references
- `scripts/esophagus_more.py` – second pass of the Esophagus chapter (December 2026): further trials, meta-analyses and guideline boxes, imported by `gen_thorax_esophagus.py`; `.github/workflows/pmids_esophagus.yml` looks up PubMed IDs for its references (`data/refs_esophagus.json`)
- `scripts/gen_stomach.py` with `scripts/stomach_common.py` and the topic modules `stomach_a_surgery.py`, `stomach_b_periop.py`, `stomach_c_rt.py`, `stomach_d_guidelines.py`, `stomach_e_advanced.py`, `stomach_f_gaps.py` – write the Stomach chapter updates and the NeoRO page Stomach/Guidelines (December 2026); `.github/workflows/pmids_stomach.yml` looks up PubMed IDs for its references
- `scripts/gen_uterus.py` with `scripts/uterus_common.py` and the topic modules `uterus_a_early.py`, `uterus_b_advanced.py`, `uterus_c_surgery.py`, `uterus_d_brachy.py`, `uterus_e_guidelines.py`, `uterus_f_sarcoma.py` – write the Uterus, Endometrium and Uterine Sarcoma updates (December 2026); `.github/workflows/pmids_uterus.yml` looks up PubMed IDs for their references
- `scripts/gen_cervix.py` with `scripts/cervix_common.py` and the topic modules `cervix_a_early.py`, `cervix_b_locadv.py`, `cervix_c_technique.py`, `cervix_d_brachy.py`, `cervix_e_guidelines.py`, `cervix_f_metastatic.py` – write the Cervix chapter updates and the NeoRO page Cervix/Recurrent_and_Metastatic (December 2026); citation data from PubMed is in `data/cervix_records.json`
- `scripts/gen_toxicity.py` with `scripts/tox_common.py` and the topic modules `tox_second.py` (second malignancies), `tox_cns.py` (brain, brainstem, hypothalamic-pituitary axis; its brain and brainstem boxes are written by `gen_cns_benign.py`), `tox_spine.py` (spinal cord), `tox_liver.py`, `tox_bowel.py` (small bowel and rectum) – write the Toxicity section updates (December 2026); `.github/workflows/pmids_toxicity.yml` looks up PubMed IDs for their references
- `scripts/gen_vvo.py` with `scripts/vvo_common.py` and the topic modules `vvo_a_vulva.py`, `vvo_b_vagina.py`, `vvo_c_ovary_first.py`, `vvo_d_ovary_parp_io.py`, `vvo_e_ovary_recurrent.py`, `vvo_f_ovary_rt.py` – write the Vulva, Vagina, Ovary and Fallopian tube updates and the trophoblastic disease box on the GYN page (December 2026); `.github/workflows/pmids_vvo.yml` looks up PubMed IDs for their references
- `scripts/gen_neuroendocrine.py` with `scripts/ne_common.py`, `scripts/ne_merge.py` and the topic modules `ne_net_trials.py`, `ne_net_guidelines.py`, `ne_nec.py`, `ne_mtc.py`, `ne_merkel.py`, `ne_neuroblastoma.py`, `ne_ppgl.py`, `ne_acc.py` – write the Neuroendocrine section updates (December 2026); the boxes for Paraganglioma, NSCLC/LCNEC and the SCLC pages are added by `gen_cns_benign.py`, `gen_thorax_nsclc_misc.py` and `gen_thorax_sclc.py`; `.github/workflows/pmids_neuroendocrine.yml` looks up PubMed IDs for their references
- `scripts/gen_hn_npc.py` with `scripts/npc_common.py` and the topic modules `npc_a_concurrent.py`, `npc_b_sequence.py`, `npc_c_io_metastatic.py`, `npc_d_rt.py`, `npc_e_early_recurrent.py`, `npc_f_overview.py`, `npc_g_toxicity.py` – write the nasopharynx updates (Head_&_Neck/Nasopharynx and its subpages, December 2026); `.github/workflows/hn_npc_pubmed.yml` reads PubMed records and open-access full texts for the searches in `data/hn_npc_queries.json`
- `scripts/gen_hn_general.py` with `scripts/hn_general_common.py` and the topic modules `hn_general_gen.py`, `hn_general_crt.py`, `hn_general_io.py`, `hn_general_neoadj.py`, `hn_general_postop.py`, `hn_general_reirr.py`, `hn_general_rm.py` – write the general Head & Neck updates (General, Concurrent Chemo-RT, Neoadjuvant Chemo, Post-op, Recurrent, Second Primary, Level I Evidence and the front page, December 2026). The Level I Evidence index is made from the update files of all head and neck pages: run the script again after another head and neck page changes. `.github/workflows/hn_general_pubmed.yml` searches PubMed; citation data of the papers used is in `data/hn_general_records.json`
- `scripts/gen_hn_rare.py` with `scripts/hn_rare_common.py` and the topic modules `hn_rare_salivary.py`, `hn_rare_acc.py` (adenoid cystic carcinoma, particles, salivary staging and guidelines), `hn_rare_sinonasal.py`, `hn_rare_thyroid_rai.py` (radioiodine, workup, staging, guidelines), `hn_rare_thyroid_ebrt.py` (external beam RT, systemic treatment, surgery, oncocytic carcinoma), `hn_rare_anaplastic.py` and `hn_rare_other.py` (mucosal melanoma, esthesioneuroblastoma, ear, temporal bone, ameloblastoma) – write the updates of those head and neck and thyroid pages (December 2026); the boxes of `hn_rare_anaplastic.py` for Thyroid/Medullary are added by `gen_neuroendocrine.py`. `.github/workflows/pubmed_hn_rare.yml` with `scripts/hn_rare_pubmed.py` runs PubMed searches while preparing an update: each result goes to a temporary branch `tmp-hn-rare/<tag>`, and a run with the tag `cleanup` deletes those branches
- `scripts/gen_hn_tech.py` with `scripts/hn_tech_common.py` and the topic modules `hn_tech_fraction.py`, `hn_tech_technique.py`, `hn_tech_particle.py`, `hn_tech_xerostomia.py`, `hn_tech_mucositis.py`, `hn_tech_dysphagia.py`, `hn_tech_orn.py`, `hn_tech_organs.py` – write the head and neck technique pages (anatomy, technique, fractionation, protons, neutrons, brachytherapy, hypoxia), the head and neck supportive care pages and the head and neck toxicity pages, with a table of dose limits on Toxicity/Head_&_Neck (December 2026). `scripts/read_pubmed.py` with `.github/workflows/read_pubmed.yml` reads PubMed records, open-access full texts and trial registrations while an update is prepared
- `.github/workflows/publish.yml` – copies the book if no copy is saved yet, then builds and publishes the site. Run it by hand with **refetch** ticked to take a fresh copy.

## Editing pages on the site

Open <https://knockitdown20.github.io/NeoRO/edit.html>, add a fine-grained GitHub key for this repository only (Contents: read and write), and an **Edit** button appears on every page in that browser. The key is kept in the browser and is sent only to GitHub. Never put a key in this repository.

Saving makes one commit: `edits/<page path>.json`, plus any new pictures in `assets/edits/`. `original/`, `updates/` and `neoro_pages/` are not touched, so deleting an edits file brings the page back as it was.

**When you update a chapter:**

1. Change `updates/`, `neoro_pages/` or the generator scripts as before. Never delete or rewrite files in `edits/` or `assets/edits/`.
2. Run `python3 scripts/check_edits.py <path>` first, to see what the owner has edited there, and again before pushing. Edits and updates to different passages are both kept. Where both changed the same passage the owner's edit stays on the page, the update's version waits in the editor for the owner to review, and the script and the build print a clash.
3. Report every clash. If an edited passage is now wrong or out of date, say so; don't change it in `edits/`.
4. `git pull --rebase` before pushing: the owner may have saved a page in the meantime.

## License and credit

The text comes from the Radiation Oncology wikibook by its contributors on Wikibooks and is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This copy, including any changes made to it, is shared under the same license. Every page on the site links to the exact Wikibooks revision it was copied from and to that page's history. The site's credits page lists the contributors to each page.

The wikibook's pictures are not copied into this repository. They are shown from Wikimedia Commons and Wikibooks, each under its own license. Pictures in `assets/` were added by NeoRO. Those in `assets/radonctalks/` are crops of Ria Mulherkar Kraft's RadOncTalks slides, used with the author's permission; they are not part of the CC BY-SA text. The few pictures there that come from someone else (National Cancer Institute charts, one Cancer Research UK drawing under CC BY-SA 4.0) are credited in their captions.

NeoRO is for education. It is not medical advice.
