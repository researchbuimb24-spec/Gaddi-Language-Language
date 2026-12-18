# Gaddi Language Library — v1.1.0 Release Report

**Version:** `1.1.0`  
**Workspace:** `C:\Users\Hp\Downloads\Gaddi-Language-Language-main`  
**Release Date:** 2026-12-18  
**Release Classification:** **RELEASE READY WITH DOCUMENTED LIMITATIONS**

---

## A. Final Dataset Statistics

### 1. Multilingual Dictionary (`data/dictionary_multilingual.json`)
- **Raw entries:** `4,352` (up `+2` from `4,350`)
- **Accepted entries (default public API):** `3,584`
- **Quarantined entries (`needs_review`, excluded by default):** `768` (`735` general Kangri LSI Ch. 2/6, `26` `radha_2020`, `4` `chakraborty_2024`, `2` `plsi_vol12_2014`, `1` `kumari_2026` Section 1.1)
- **Total senses:** `4,409`
- **Newly added entries in v1.1.0:** **`2`** genuinely non-duplicate Bharmauri/Gaddi entries directly verified against `data/source_intake/LSI_HIMACHAL_PRADESH.pdf` Chapter 2:
  - `gaddi-dict-4351` / `gaddi-uni-01972` — `घिरणा फिरणा` (`ghirna fhirna`, verb, `'transplant'`, p. 105, Section 4.2.4)
  - `gaddi-dict-4352` / `gaddi-uni-01973` — `गैरा माँस` (`gayra mãs`, noun, `'beef'`, p. 81, Section 2.4 `-yr-` cluster)
  - Chapter 6 (`pp. 1089–1100`, column `Bharmauri/Gaddi`) yielded `0` additional entries (`444` non-empty items already represented; remaining `55` rows blank/dashed in the Bharmauri/Gaddi column).

### 2. Variety Distribution (`dictionary_multilingual.json`)

| Variety ID | Accepted (Default) | Raw Total | Scope |
| :--- | :---: | :---: | :--- |
| `hp_chamba_bharmaur` | **2,280** | **2,291** | Chamba/Bharmaur HP baseline (`documented_other_variety` / `comparative_only`) |
| `hp_kangra_palampur` | **1,054** | **1,071** | Palampur Gaddi (`kumari_2026`, `bailey_1908`, `mehta_2019`, curated `radha_2020`) |
| `jk_doda_bhadarwah` | **133** | **133** | Bhadarwah/Saraj J&K (`dar_sheikh_2022`, `kumar_2019`, `chandar_2024`) |
| `jk_bhaderwah_doda` | **99** | **99** | Bhaderwah Doda J&K (`dar_sheikh_2022`, restored Exp 5) |
| `jk_general` | **15** | **19** | General J&K Gaddi (`kumar_2019`, `chakraborty_2024`; `4` `needs_review`) |
| `jk_kathua_bani` | **3** | **3** | Kathua/Bani J&K (`kumar_2019`) |
| `comparative_unlocated` | **0** | **736** | `735` general Kangri (LSI HP Ch. 2/6) + `gaddi-dict-3880` (`needs_review`) |
| **Total** | **3,584** | **4,352** | `250` J&K accepted (`254` raw); `3,334` HP accepted |

### 3. Translation Status & Field-Level Provenance (`4,409` Senses)
- **`translation_status` counts:**
  - `translation_equivalent`: **4,156** (includes all `1,581` non-Grierson editorial senses reclassified in provenance remediation + `2` v1.1.0 entries)
  - `cross_source_supported`: **179**
  - `needs_review`: **74**
  - `source_attested` (bundle-level with editorial AS/BN): **0**
- **Field-level `translation_provenance` (`4,409 / 4,409` senses):** Distinguishes `original_headword` and `definition_en` (`source_attested` when locally staged PDF verified; `cited_unverified_source`, `ethnobotanical_candidate_unverified`, or `needs_review_erroneous_citation` otherwise) from `definition_hi`, `definition_ur`, `definition_as`, and `definition_bn` (`editorial_translation_equivalent`).

### 4. Companion Canonical Datasets & Registries
- `data/dictionary_unified.json`: `1,927` entries (`1,784` unique headwords, `2,472` attestations)
- `data/vocabulary.json`: `91` accepted / `101` raw (`10` quarantined `needs_review`)
- `data/lexicon_jk.json`: `105` entries (`dar_sheikh_2022`, `verified_jk_lexical`)
- `data/cultural_terms_jk.json`: `25` entries (`kumar_2019`, `chandar_2024`, `chakraborty_2024`)
- `data/lexicon_comparative.json`: `29` entries
- `data/sources.json`: **26** registered sources
- Total unverified entries excluded by default (`get_unverified_entries()`): **`778`** (`768` multilingual + `10` vocabulary)

### 5. SQLite Database Records (`data/gaddi.db` & `src/gaddi/resources/gaddi.db`)
- **Total entries indexed:** `6,539` (`4,352` `multilingual`, `1,927` `unified`, `105` `jk_lexical`, `101` `vocabulary`, `29` `comparative`, `25` `jk_cultural`)
- **Accepted vs. quarantined (`is_quarantined`):** `5,761` accepted / `778` quarantined
- **Total senses indexed:** `6,668`
- **Total attestations indexed:** `7,504`
- **Relational registries:** `11` varieties, `26` sources
- **Canonical JSON SHA-256 digest:** `d38dfb8152f963f078b8fe8feb5bcc669187a3e1681614e8c2b800f4edf4432c`

---

## B. Source and Provenance Status

- **Completed Corrections (Phases 1–9):** Migrated all `336` (`dm`) and `499` (`du`) misattributed `census_2011` citations to `census_2023_lsi` (`verified: true` against `LSI_HIMACHAL_PRADESH.pdf` pp. `1089–1100`); flagged erroneous `plsi_vol12_2014` records `needs_review`; corrected `radha_2020` (`PMC7054805`, Thakur/Singh/Puri 2020) and `zoller_2023` (Harrassowitz 2023) bibliography; removed false local-intake file claims from `docs/sources_and_bibliography.md`; restored all `140` misattributed Expansion 5 entries (`gaddi-dict-3626`–`3771`); isolated `735` general Kangri LSI Ch. 2/6 entries in `comparative_unlocated` (`needs_review`); fixed J&K (`chandar_2024`, `chakraborty_2024`) and Kumari Section 1.1 variety assignments; implemented field-level `translation_provenance`; cleared non-IPA strings from `lemma_ipa` into `original_transcription` (`2,617` in `dm`, `1,117` in `du`, `1` in `voc`).
- **Locally Available Primary Sources (`data/source_intake/`):**
  - `LSI_HIMACHAL_PRADESH.pdf` (Census 2023 ORGI; full 1,159-page PDF verified)
  - `dar_sheikh_2022.pdf` (Dar & Sheikh 2022; full 14-page PDF verified)
  - `jambu_gaddi_raw.json`, `jambu_ga_data.json` (secondary aggregator extracts)
- **Dialect Limitations & Uncertain Material:** Kangri (`Ch. 2 pp. 235–282` and `Ch. 6 pp. 1077–1088`) is never equated with Palampur Gaddi (`hp_kangra_palampur`); J&K descriptive lexical evidence remains confined primarily to Dar & Sheikh (2022) (Bhaderwah/Doda), with `kumar_2019`/`chandar_2024`/`chakraborty_2024` treated strictly as cultural/ecological or review items. Complete coverage of Kathua, Udhampur, Mandi, Kullu, or all Gaddi sub-varieties is not claimed.

---

## C. SQLite / FTS5 Subsystem

- **Schema (`src/gaddi/database.py`, `SCHEMA_VERSION = "1.1.0"`):** Enforces `PRAGMA foreign_keys = ON`, transactional builds (`meta`, `varieties`, `sources`, `entries`, `senses`, `attestations`), and B-tree indexes across headwords, varieties, datasets, domains, quarantine flags, and citations.
- **FTS5 (`entries_fts`):** Configured with `tokenize='unicode61 remove_diacritics 0'` to preserve Devanagari vowel signs/virama, Perso-Arabic script marks, Assamese, Bengali, and IPA diacritics.
- **Supported Search & Ranking:** Exact multi-script lookup (`lookup_database`), FTS5 search (`search_database`, `GaddiDatabase.search`) across Devanagari, Roman transcription, English, Hindi, Urdu, Perso-Arabic, Assamese, and Bengali, optional `prefix=True` matching, deterministic BM25 column-weighted ranking, punctuation/operator sanitization, empty-query safety, canonical SHA-256 sync detection (`DatabaseNotFoundError` / `DatabaseOutOfSyncError`), and mandatory default exclusion of all `UNVERIFIED_EVIDENCE_STATUSES`.
- **CLI & Build/Rebuild:**
  - `gaddi db build [--output PATH]`
  - `gaddi db check`
  - `gaddi db stats`
  - `gaddi db search <query> [--dataset ...] [--variety ...] [--jk-only] [--lang ...] [--prefix] [--include-unverified]`
- **Known Limitations:** FTS5 `unicode61` provides tokenization and Latin case folding only — it does not perform morphological stemming, cross-script transliteration, or fuzzy edit-distance matching (`remove_diacritics 0` preserves exact diacritical distinctions). See [SQLITE_FTS5_GUIDE.md](SQLITE_FTS5_GUIDE.md).

---

## D. Quality Assurance & Test Results

- **Test Suite (`python -m pytest -q --tb=short`):** **200 passed**, `0` failed, `0` skipped across 20 test modules.
- **Resource Sync (`python -m gaddi.cli sync --check`):** **100% synchronized** (30/30 canonical JSON datasets match byte-for-byte between `data/` and `src/gaddi/resources/`).
- **Dataset Validator (`python -m gaddi.cli validate`):** **0 blocking errors** across all collections.
- **SQLite Sync & Integrity (`python -m gaddi.cli db check`):** **IN SYNC**, `0` foreign-key violations, FTS5 integrity check passed, canonical digest verified.
- **Package Build (`python -m build`):** Built `dist/gaddi-1.1.0-py3-none-any.whl` (`3,036,644` bytes; `51` archive entries) and `dist/gaddi-1.1.0.tar.gz` (`3,081,102` bytes; `82` entries). Both archives verified to contain `DATA-LICENSE.md`, `LICENSE`, all `30` canonical JSON files, and `gaddi/resources/gaddi.db` with zero temporary/backup artifacts.
- **Isolated Wheel Installation (outside repository):** Clean `venv` install from `gaddi-1.1.0-py3-none-any.whl` passed all import, version (`1.1.0`), lookup (`घिरणा फिरणा`, `सब`, `बापू`), multilingual FTS5 search (`transplant`, `गोमांस`, `پانی`, `ঘোঁৰা`, `জল`), default quarantine exclusion (`जंगली पालक`, `Palak`, `gaddi-dict-2872`, `gaddi-dict-3895`), explicit `include_unverified=True` opt-in, `gaddi db check`, `gaddi db stats`, and isolated `build_database` rebuild checks (`exit code 0`).

---

## E. Release Readiness Assessment

**Verdict: `RELEASE READY WITH DOCUMENTED LIMITATIONS`**

All software, database, validation, test, packaging, and isolated installation criteria pass with zero blocking errors. Scientific limitations (quarantined Kangri/ethnobotanical/PLSI subsets and unstaged primary texts) are explicitly quarantined from default public results and transparently documented.

---

## F. Remaining Work (Post-v1.1.0 Research Queue)

1. **General Kangri Arbitration (`735` records in `comparative_unlocated` / `needs_review`):** Requires dedicated Palampur vs. Kangri comparative review against `kumari_2026` and dialect fieldwork before any promotion.
2. **Ethnobotanical Verification (`26` `needs_review` + `19` `documented_other_variety` `radha_2020` entries, plus `4` absent candidates `sl_no 11, 16, 20, 27`):** Requires staging the `PMC7054805` XML/PDF locally and reconciling Chamba vs. Kangra plant attributions.
3. **PLSI Volume 11 Consultation (`11` active `plsi_vol12_2014` records):** Requires physical/library inspection of PLSI Vol. 11 (*The Languages of Himachal Pradesh*, Ch. 7) to replace erroneous Vol. 12 citations with verified references.
4. **Primary Text Staging for Unstaged Historical/Secondary Sources:** Staging public-domain (`grierson_1916`, `grierson_1928`, `bailey_1908`), open-access (`kumari_2026` PDF, `mehta_2019`, `chandar_2024`), and institutional sources (`dar_2022_thesis`, `dar_ahmad_2024`, `shashi_1977`, `zoller_2023`, `kaul_2006`) to verify remaining `verified: false` citations.
