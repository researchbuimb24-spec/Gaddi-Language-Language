# Gaddi Language Library — Source Verification Backlog

**Workspace:** `C:\Users\Hp\Downloads\Gaddi-Language-Language-main`  
**Audit Date:** 2026-12-18  
**Policy:** No citations, pages, dialects, or evidence statuses may be upgraded on assumption; unresolved defects remain documented here until primary texts are inspected.

---

## 1. Citation Audit Summary (Resolved vs. Open Defects)

| Audit Category | Already Resolved in Code/Data | Remaining Open Backlog |
| :--- | :--- | :--- |
| **1916 vs. 1928 Grierson Year Split** | **Resolved:** `grierson_1928` registered in `data/sources.json`; `281` `grierson-lsi1928[...]` attestations in `dictionary_multilingual.json` and `195` in `dictionary_unified.json` re-pointed to `grierson_1928`. | Primary page verification against 1916 & 1928 scans pending local staging in `data/source_intake/`. |
| **Grierson `translation_status` (`source_attested`)** | **Resolved:** `162` Grierson senses reclassified to `translation_equivalent` (`definition_as`/`definition_bn` are editorial). | **1,581** non-Grierson `source_attested` senses in `dictionary_multilingual.json` still carry editorial `as`/`bn` glosses. |
| **Grierson -> Kumari Misattribution (6 entries)** | **Resolved:** `gaddi-dict-3654`–`3658`, `3669` re-attributed to `kumari_2026` (`Table B.1` / `C.1`). | **140** remaining `"Unified Baseline Lexicon"` entries (`gaddi-dict-3626`–`3771`) still carry `grierson_1916` + `hp_chamba_bharmaur`. |
| **`census_2011` -> `census_2023_lsi` Mismatch (BL-01)** | **Resolved:** All `336` attestations (`323` entries) in `dm` and `499` (`472` entries) in `du` verified against `LSI_HIMACHAL_PRADESH.pdf` pp. 1089–1100 and moved to `census_2023_lsi` (`verified: true`); demographic `census_2011` untouched. | — |
| **140 Exp 5 Conflated Entries (BL-02)** | **Resolved:** All `140` (`gaddi-dict-3626`–`3771`, excl. 6 Kumari) restored from `du` (`99` `dar_sheikh_2022` `verified: true` against PDF, `14` `kumar_2019`, `8` `chakraborty_2024`, `2` `chandar_2024`, `17` HP historical/census). | Physical staging needed for `kumar_2019`, `chakraborty_2024`, `chandar_2024`. |
| **Kangri vs. Palampur Dialect Split (BL-03 / BL-06)** | **Resolved:** `735` general Kangri entries (`Ch. 2 pp. 235–282` & `Ch. 6 pp. 1077–1088`) moved from `hp_kangra_palampur` -> `comparative_unlocated` (`needs_review`); J&K & Kumari Sec 1.1 dialect errors fixed. | Individual arbitration of the `735` Kangri forms vs. Palampur Gaddi (`kumari_2026`). |
| **Non-Grierson Editorial Translations (BL-04)** | **Resolved:** All `1,581` non-Grierson `source_attested` senses moved to `translation_equivalent`; field-level `translation_provenance` added across all `4,407` senses (`0` AS/BN claims remain). | — |
| **`plsi_vol12_2014` Publication Mismatch (BL-05)** | **Quarantined / Cleaned:** `2` `dm`, `2` `voc`, and `7` primary-PLSI cultural records flagged `needs_review`; `3` spurious trailing suffixes removed (`fest-002`, `fest-005`, `deity-004`). | Inspect PLSI Vol. 11 (HP, Ch. 7) to verify original pages without guessing. |
| **Bibliographic & IPA/Takri Fixes (BL-07 / Phase 7)** | **Resolved:** Fixed `radha_2020` (`PMC7054805` Thakur, Singh & Puri), `zoller_2023` (Harrassowitz 2023), removed false §4 local-file claims, and cleared `2,617` non-IPA `dm` (`1,117` `du`, `1` `voc`) strings from `lemma_ipa` into `original_transcription`. | Primary PDFs for Tier 2/3 & PLSI Vol. 11 still pending local staging (see `BL-08`, `BL-09`). |

---

## 2. Detailed Verification Backlog (Open Issues)

### BL-01 (`[RESOLVED]`): `census_2011` Source ID Pointing to Census 2023 Publication
- **Files:** `data/dictionary_multilingual.json` (**336** attestations across **323** entries), `data/dictionary_unified.json` (**499** attestations).
- **Evidence:** Every `census_2011` lexical attestation has `page_or_section` formatted as `census2023himachal[p. 1089–1100, item ..., Bharmauri/Gaddi]`, whereas `sources.json` defines `census_2011` as the 2011 *Demographic Mother Tongue Table C-16* (`is_jk_primary: true`).
- **Required Fix:** Verify each item against `data/source_intake/LSI_HIMACHAL_PRADESH.pdf` (pp. 1089–1100) and migrate `source_id` from `census_2011` to `census_2023_lsi` (merging duplicate `census_2023_lsi` attestations cleanly without losing item numbers).

### BL-02 (`[RESOLVED]`): 140 Expansion 5 `"Unified Baseline Lexicon"` Conflated Entries (`gaddi-dict-3626`–`3771`)
- **Files:** `data/dictionary_multilingual.json` (`gaddi-dict-3626`–`3771`, excluding the 6 fixed `kumari_2026` items).
- **Evidence:** Cross-checking against `data/dictionary_unified.json` shows these 140 entries were flattened to `source_id: "grierson_1916"`, `page_or_section: "Unified Baseline Lexicon"`, and `variety_id: "hp_chamba_bharmaur"`, even though **92** match `dar_sheikh_2022` (`jk_bhaderwah_doda`), **14** match `kumar_2019` (`jk_general`/`jk_doda_bhadarwah`), **8** match `chakraborty_2024`, **2** match `chandar_2024`, **2** match `kumari_2026`, and **100** duplicate lemmas already present in `jk_doda_bhadarwah`.
- **Required Fix:** Conduct entry-by-entry reconciliation against `dictionary_unified.json` and `dar_sheikh_2022.pdf`; quarantine contested records as `disputed` or restore true primary source & deduplicate without silent deletion.

### BL-03 (`[RESOLVED / QUARANTINED]`): General Kangri (`LSI_HIMACHAL_PRADESH.pdf`) Labeled as Palampur Gaddi (`hp_kangra_palampur`)
- **Files:** `data/dictionary_multilingual.json` (**735** `census_2023_lsi` entries tagged `hp_kangra_palampur`, including 379 citing `"Chapter 2 (Kangri section), pp. 235–282"` and Chapter 6 Kangri columns).
- **Evidence:** In `data/source_intake/LSI_HIMACHAL_PRADESH.pdf`, Chapter 2 pp. 235–282 documents **Kangri** (the regional language of Kangra), not Palampur **Gaddi** (`hp_kangra_palampur` in `varieties.json`).
- **Required Fix:** Audit whether a distinct comparative variety ID (`hp_kangra_general_kangri`) is required or whether non-Gaddi Kangri items should be quarantined/separated from Palampur Gaddi (`kumari_2026`).

### BL-04 (`[RESOLVED]`): Non-Grierson `source_attested` Senses Carrying Editorial Assamese & Bengali Glosses
- **Files:** `data/dictionary_multilingual.json` (**1,581** remaining senses).
- **Breakdown by source:** `census_2023_lsi` (`1,300` senses, incl. `148` Exp6), `census_2011` (`209`), `dar_sheikh_2022` (`104`, incl. `5` Exp6), `bailey_1908` (`75`, incl. `27` Exp6), `kumari_2026` (`71`, incl. `43` Exp6), `mehta_2019` (`19`), `shashi_1977` (`9`), `chakraborty_2024` (`4`), `plsi_vol12_2014` (`2`), `chandar_2024` (`1`) *(counts overlap across multi-source entries)*.
- **Evidence:** None of these primary sources publish Assamese or Bengali translations.
- **Required Fix:** Either restrict `source_attested` strictly to senses where all displayed translations are source-attested (reclassifying editorial AS/BN entries to `translation_equivalent`) or introduce per-language `translation_status` metadata (`en`/`hi` vs. `as`/`bn`).

### BL-05 (`[QUARANTINED / CLEANED]`): `plsi_vol12_2014` Citation Mismatch
- **Files:** `data/dictionary_multilingual.json` (`gaddi-dict-3895` `नरसिंगा`, `gaddi-dict-3896` `ढोल`, `p. 122`), `data/vocabulary.json` (`2` entries), `data/stories.json` (`gaddi-story-005`), `data/songs.json` (`gaddi-song-002`, `006`), `data/proverbs.json` (`gaddi-prov-002`), `data/deities.json`, `data/festivals.json`, `data/culture.json`.
- **Evidence:** `data/sources.json` states PLSI Vol. 12 (2014, *The Languages of Jammu & Kashmir*) **omits Gaddi**, whereas PLSI Vol. 11 (*Himachal Pradesh*, 2015 Hindi / 2017 English) covers Gaddi.
- **Required Fix:** Inspect both PLSI Vol. 11 and Vol. 12; re-point Himachal Gaddi citations to a newly registered `plsi_vol11_2015` / `plsi_vol11_2017` source if verified, or mark `needs_review`.

### BL-06 (`[RESOLVED / QUARANTINED]`): Unsupported Dialect Assignments for J&K and Kangri Sources
- **Chandar (2024) & Chakraborty (2024) labeled `hp_chamba_bharmaur`:**
  - `data/dictionary_multilingual.json`: `gaddi-dict-3891` (`चंदरहार`, `chandar_2024`), `gaddi-dict-3892`, `3894`, `3905`, `3906` (`chakraborty_2024`).
  - `data/vocabulary.json`: `5` `chakraborty_2024` entries and `1` `chandar_2024` entry labeled `hp_chamba_bharmaur` (`comparative_only`).
  - *Issue:* Both works document Jammu & Kashmir Gaddi (Saraj/Doda and J&K general), not Chamba HP.
- **Kumari et al. (2026) labeled `hp_chamba_bharmaur`:**
  - `data/dictionary_multilingual.json`: `gaddi-dict-3880` (`घोमंतू`, citing *only* `kumari_2026` `Section 1.1, p. 19`), plus `13` multi-source entries (`0967`–`1643`) where `kumari_2026` co-occurs with `grierson_*` / `census_*`.
  - `data/vocabulary.json`: `3` `kumari_2026` entries tagged `hp_chamba_bharmaur`.
- **Bailey (1908) & Radha/Thakur (2020) dialect splits:**
  - `bailey_1908` (`123` entries: `93` Chamba, `30` Kangra) requires verification of exact Chamba vs. Dharmsala/Kangra section pages (`pp. 42–55`).
  - `radha_2020` (`45` entries: `17` Chamba, `28` Kangra) splits entries by district even though `ethnobotanical_candidates_review.json` lists `"Chamba & Kangra districts, HP"` uniformly for all 49 rows.

### BL-07 (`[RESOLVED]`): Bibliographic Errors in `data/sources.json` & `docs/sources_and_bibliography.md`
- **`radha_2020` (`PMC7054805`):** `sources_and_bibliography.md` cites *Journal of Ethnobiology and Ethnomedicine* (`16:21`, DOI `10.1186/s13002-020-00368-4`), whereas `PMC7054805` (*Exploration of Wild Edible Plants Used as Food by Gaddis—A Tribal Community of the Western Himalaya*, Feb 2020) is published in *The Scientific World Journal* (DOI `10.1155/2020/6280153`, authors listed as Arti Thakur, Somvir Singh, Sunil Puri). Requires primary XML/PDF verification to resolve author-name discrepancy (`Radha` vs. `Arti Thakur`).
- **`zoller_2023`:** `data/sources.json` and `docs/sources_and_bibliography.md` list the title of Zoller's 2005 book (*A Grammar and Dictionary of Indus Kohistani*) under `year: 2023`, instead of his 2023 Harrassowitz monograph (*Indo-Aryan and the Linguistic History and Prehistory of North India*, *Neuindische Studien* Vol. 20). Also `jambu_cdial_gaddi` (`29` `dm` entries) embeds `zoller2023[...]` citations overlapping with `zoller_2023`.
- **`docs/sources_and_bibliography.md` Section 4:** Still falsely claims `grierson_lsi_vol9_pt4.txt`, `bailey_1908_northern_himalayas.txt`, and `A_Grammar_of_Gaddi.pdf` are staged in `data/source_intake/`.

### BL-08 (Medium): Unverified Ethnobotanical Candidate Backlog (49 Candidates)
- **26 `needs_review` entries** (`gaddi-dict-2433`..`2476` subset) remain quarantined until primary PDF verification and Chamba vs. Kangra disambiguation.
- **2 duplicate `Ficus palmata` entries** (`gaddi-dict-2459`, `gaddi-dict-2473`) remain in `needs_review` pending Table 2 vs. Table 3 reconciliation.
- **4 un-ingested/collapsed candidates** (`sl_no 11` `बड़ी ततोद`, `sl_no 16` `कैंथ`, `sl_no 27` `घांदली`, `sl_no 20` *Urtica dioica* `आईन`) await primary verification before any decision.
- **19 `documented_other_variety` Radha entries** still have sense `translation_status: "needs_review"` and lack local primary PDF verification.

### BL-09 (Low/Ongoing): Unstaged Page-Level Verification Queue
- `grierson_1916` (`406` `dm`, `23` `du`, `22` `lc`, `1` story)
- `grierson_1928` (`281` `dm`, `195` `du`)
- `bailey_1908` (`123` `dm`)
- `mehta_2019` (`24` `dm`, `127` `verb_paradigms.json`)
- `kumari_2026` (full PDF not staged locally, though 9 extracted datasets exist in `data/`)
- `shashi_1977` (`9` `dm`, `13` `voc`, `16+` oral/cultural records)
- `kumar_2019`, `chandar_2024`, `chakraborty_2024`, `zoller_2023`, `nirmohi_duggar`, `jkaacl_archive`
