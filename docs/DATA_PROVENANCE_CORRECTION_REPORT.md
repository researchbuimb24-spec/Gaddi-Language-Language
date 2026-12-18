# Gaddi Language Library — Data & Provenance Correction Report

**Workspace:** `C:\Users\Hp\Downloads\Gaddi-Language-Language-main`  
**Audit Milestone:** Comprehensive Data, Source Attribution, Dialect, Translation Provenance, Ethnobotany, & IPA/Takri Remediation (Phases 1–9)  
**Policy Enforced:** Zero fabricated citations, zero silent deletions, strict dialect isolation, default quarantine of `needs_review`, and preservation of all backups (`backups/`, `*.bak*`) and original intake sources (`data/source_intake/`).

---

## 1. Before / After Dataset Counts

| Metric | Before Correction | After Correction | Delta / Notes |
| :--- | :---: | :---: | :--- |
| `dictionary_multilingual.json` Raw Entries | **4,350** | **4,350** | `0` deleted |
| `dictionary_multilingual.json` Accepted (Default API) | **4,324** | **3,582** | `-742` newly quarantined into `needs_review` |
| `dictionary_multilingual.json` Quarantined (`needs_review`) | **26** | **768** | `26` Radha + `735` Kangri + `2` PLSI Vol. 12 + `4` Chakraborty + `1` Kumari Sec 1.1 |
| `dictionary_multilingual.json` Total Senses | **4,407** | **4,407** | `100%` annotated with field-level `translation_provenance` |
| `dm` Variety: `hp_chamba_bharmaur` (Accepted / Raw) | 2,409 / 2,418 | **2,278 / 2,289** | `-131` accepted / `-129` raw (123 J&K Exp 5 restored; 8 moved to J&K / unlocated / PLSI quarantine) |
| `dm` Variety: `hp_kangra_palampur` (Accepted / Raw) | 1,789 / 1,806 | **1,054 / 1,071** | `-735` general Kangri LSI Ch. 2/6 entries isolated |
| `dm` Variety: `comparative_unlocated` (Accepted / Raw) | 0 / 0 | **0 / 736** | `735` Kangri LSI + `gaddi-dict-3880` (`needs_review`) |
| `dm` Variety: J&K `jk_*` Total (Accepted / Raw) | 126 / 126 | **250 / 254** | `jk_doda_bhadarwah` (133), `jk_bhaderwah_doda` (99), `jk_general` (15 acc / 19 raw), `jk_kathua_bani` (3) |
| `dm` Evidence: `verified_jk_lexical` | 126 | **225** | `+99` verified Dar & Sheikh (2022) Exp 5 entries |
| `dm` Evidence: `jk_cultural_term` / `jk_place_or_ecological_term` | 0 / 0 | **20 / 5** | `+24` restored Exp 5 (`kumar_2019`, `chakraborty_2024`, `chandar_2024`) + `gaddi-dict-3891` |
| `dm` Evidence: `documented_other_variety` | 616 | **608** | `-8` (`gaddi-dict-3880`, `3891`, `3892`, `3894`, `3895`, `3896`, `3905`, `3906`) |
| `dm` Evidence: `comparative_only` | 3,582 | **2,724** | `-735` Kangri + `-123` J&K Exp 5 |
| `dm` Sense Status: `source_attested` | **1,581** | **0** | All `1,581` non-Grierson editorial senses moved to `translation_equivalent` |
| `dm` Sense Status: `translation_equivalent` | 2,573 | **4,154** | `+1,581` |
| `dm` Sense Status: `cross_source_supported` / `needs_review` | 179 / 74 | **179 / 74** | Preserved |
| `dm` Non-Null `lemma_ipa` Entries | 3,946 | **1,329** | `2,617` non-IPA Roman/Indological/broad-ASCII values cleared (all preserved in `original_transcription`) |
| `vocabulary.json` Accepted / Raw | 101 / 101 | **91 / 101** | `10` quarantined (`needs_review`): `voc-054..056`, `081`, `083`, `085`, `086`, `098..100` |
| Total Unverified Entries Across Public API (`get_unverified_entries()`) | **26** | **778** | `768` (`dm`) + `10` (`voc`) |

---

## 2. Phase-by-Phase Corrections & Supporting Evidence

### Phase 1 — Census Source-ID Correction (BL-01)
- **Primary Evidence Inspected:** `data/source_intake/LSI_HIMACHAL_PRADESH.pdf` (pp. 1089–1100, Chapter 6 *Comparative Lexicon of Indo-Aryan Languages*, column `Bharmauri/Gaddi`, items `1`–`500`).
- **Findings:**
  - Every `census_2011` lexical attestation across the entire repository (`336` attestations across `323` entries in `data/dictionary_multilingual.json`, and `499` attestations across `472` entries in `data/dictionary_unified.json`) carried `page_or_section` strings formatted as `census2023himachal[p. 1089–1100, item N, Bharmauri/Gaddi]`.
  - Direct verification against `LSI_HIMACHAL_PRADESH.pdf` matched **336 / 336** (`dm`) and **499 / 499** (`du`) citations (`0` mismatches) to Chapter 6 printed pages `1089`–`1100` (`Bharmauri/Gaddi` column).
  - Genuine 2011 demographic records in `data/sources.json` (`census_2011`, `census_2011_c16`, `census_2011_st14`) contain `0` lexical entries and were left untouched.
- **Changes Made:**
  - Migrated `attestation["source_id"]` from `"census_2011"` to `"census_2023_lsi"` on all **336** `dm` attestations and **499** `du` attestations.
  - Preserved original `page_or_section` citations verbatim and set `verified: true` after direct PDF item verification.
  - Post-correction lexical entry count under `census_2023_lsi`: `2,327` (`dm`), `1,069` (`du`); remaining lexical attestations under `census_2011`: `0`.

### Phase 2 — PLSI Bibliography Correction (BL-05)
- **Evidence:** `data/sources.json` confirms directly from table-of-contents inspection that PLSI Vol. 12 (*The Languages of Jammu & Kashmir*, 2014, ISBN `978-81-250-5517-4`) **omits Gaddi**. Orient Blackswan's catalog places Gaddi as Chapter 7 of PLSI **Vol. 11** (*The Languages of Himachal Pradesh*), which is not staged locally, leaving exact page numbers (`pp. 112–125`) unverifiable. Per strict rules, no unverified PLSI Vol. 11 year, page range, or author ID was invented.
- **Changes Made:**
  - **`data/dictionary_multilingual.json`:** `gaddi-dict-3895` (`नरसिंगा`), `gaddi-dict-3896` (`ढोल`) preserved with original `plsi_vol12_2014, p. 122` (`verified: false`), reclassified to `evidence_status: "needs_review"` (quarantined by default), and annotated with `metadata["plsi_audit"]`.
  - **`data/vocabulary.json`:** `gaddi-voc-085` (`नरसिंगा`), `gaddi-voc-086` (`ढोल`) preserved with `plsi_vol12_2014, p. 122` (`verified: false`), reclassified to `evidence_status: "needs_review"`.
  - **Oral & Cultural Datasets (`6` files, `10` records):**
    - Removed unverified spurious trailing `"; PLSI Vol. 12 (2014)"` from `source_citation` on `gaddi-fest-002` (`chakraborty_2024`), `gaddi-fest-005` (`shashi_1977`), and `gaddi-deity-004` (`shashi_1977`).
    - Flagged the **7** records whose primary `source_id` is `"plsi_vol12_2014"` (`gaddi-fest-004`, `gaddi-deity-003`, `gaddi-prov-002`, `gaddi-cult-004`, `gaddi-song-002`, `gaddi-song-006`, `gaddi-story-005`) as `evidence_status: "needs_review"`, appending an explicit `[UNVERIFIED PLSI Vol. 12 citation...]` warning to `source_citation`.
  - **`data/sources.json`:** Updated `plsi_vol12_2014.notes` documenting the J&K vs. HP volume mismatch and quarantine status.

### Phase 3 — Bibliographic Corrections (BL-07)
- **`radha_2020` (`PMC7054805`):**
  - Updated `data/sources.json` (`radha_2020`): corrected `authors` to `["Arti Thakur", "Somvir Singh", "Sunil Puri"]`, added `journal: "The Scientific World Journal"`, `volume: "2020"`, `article_id: "6280153"`, `doi: "10.1155/2020/6280153"`, `pmcid: "PMC7054805"`, `pmid: "32148467"`, while preserving `id: "radha_2020"` for foreign-key compatibility.
  - Updated `docs/sources_and_bibliography.md` (§2 item 11c and §3 summary table), removing the erroneous *Journal of Ethnobiology and Ethnomedicine* (`16:21`, DOI `10.1186/s13002-020-00368-4`) citation.
  - Updated `"Radha et al. (2020)"` attribution strings across all **45** `radha_2020` records in `data/dictionary_multilingual.json` and `docs/phase2_audit_trail.json`.
- **`zoller_2023`:**
  - Updated `data/sources.json` (`zoller_2023`): corrected `title` from Zoller's 2005 *A Grammar and Dictionary of Indus Kohistani* to `"Indo-Aryan and the Linguistic History and Prehistory of North India"`, added `series: "Neuindische Studien"`, `volume: 20`, `publisher: "Harrassowitz Verlag, Wiesbaden"`, `isbn: "978-3-447-12014-2 (Print) / 978-3-447-39381-2 (E-Book)"`, and marked `access_status: "catalogue_verified_pages_inaccessible"`.
  - Updated `docs/sources_and_bibliography.md` (§2d) and `docs/DICTIONARY_EXPANSION_AUDIT.md` (Jambu §5).
- **`docs/sources_and_bibliography.md` Section 4 (Local Intake Verification):**
  - Removed false claims that `grierson_lsi_vol9_pt4.txt`, `bailey_1908_northern_himalayas.txt`, and `A_Grammar_of_Gaddi.pdf` exist in `data/source_intake/`. Explicitly listed only the actual local files (`LSI_HIMACHAL_PRADESH.pdf`, `dar_sheikh_2022.pdf`, `jambu_gaddi_raw.json`, `jambu_ga_data.json`).

### Phase 4 — Dialect Classification Audit (BL-02, BL-03, BL-06)
1. **Expansion 5 Conflated Lexemes (`140` entries, `gaddi-dict-3626`–`3771`, excl. 6 previously fixed `kumari_2026` items):**
   - All **140** matched `data/dictionary_unified.json` (`0` unmatched) after previously having their attestations flattened to `grierson_1916` / `"Unified Baseline Lexicon"` / `hp_chamba_bharmaur`:
     - **99 entries (`dar_sheikh_2022`):** Verified directly against `data/source_intake/dar_sheikh_2022.pdf`; restored to `variety_id: "jk_bhaderwah_doda"`, `evidence_status: "verified_jk_lexical"`, `verified: true` (`metadata["exp5_remediation"]` records matching `dictionary_unified.json` IDs without deleting records).
     - **24 J&K cultural/ecological entries:** Restored to their genuine J&K sources, varieties, and non-linguistic cultural/ecological statuses (`verified: false`, unstaged Tier 3): `14` `kumar_2019` (`jk_general`: 7, `jk_doda_bhadarwah`: 4, `jk_kathua_bani`: 3), `8` `chakraborty_2024` (`jk_general`), `2` `chandar_2024` (`jk_doda_bhadarwah`).
     - **17 HP historical/census/Kumari entries:** Kept `hp_chamba_bharmaur` / `comparative_only` while restoring actual citations (`grierson_1916`, `grierson_1928`, `census_2023_lsi`, `kumari_2026`).
2. **Census 2023 Kangri Section (`735` entries + `4` Kumari/Bharmauri overlap entries):**
   - Direct inspection of `LSI_HIMACHAL_PRADESH.pdf` confirmed TOC Chapter 2 *Kangri* (N. Gopalakrishnan, printed pp. `235`–`282`; PDF `82` citations using `p. 283–297` correspond to PDF 1-based page indices for printed `pp. 263–277`) and Chapter 6 *Comparative Lexicon* (printed pp. `1077`–`1088`, column `Kangri`) document **general Kangri**, not Palampur Gaddi (`hp_kangra_palampur`).
   - All **735** records (`379` Ch. 2 + `356` Ch. 6) were moved from `hp_kangra_palampur` -> `comparative_unlocated` (existing controlled variety; no invented dialect ID) with `evidence_status: "needs_review"` (quarantined by default), preserving original `page_or_section` citations verbatim, adding `verified: true` against `LSI_HIMACHAL_PRADESH.pdf`, adding `pdf_page_offset_note` on the `82` PDF-indexed citations, and recording `dialect_attribution_status: "unresolved_general_kangri_vs_palampur_gaddi"`.
   - On `gaddi-dict-1069` (`मũ`) and `dictionary_unified.json` (`gaddi-uni-00134`, `00172`, `00297`), preserved primary `hp_kangra_palampur` (`kumari_2026`) and annotated the `census_2023_lsi` attestation `context` as comparative Bharmauri cognate.
3. **J&K Research Assigned to `hp_chamba_bharmaur` (`chandar_2024`, `chakraborty_2024`):**
   - **`chandar_2024` (`gaddi-dict-3891`, `gaddi-voc-079` `चंदरहार`):** Reassigned `hp_chamba_bharmaur` -> `jk_doda_bhadarwah`, `evidence_status: "jk_cultural_term"`, `verified: false` (matches Chandar 2024 Saraj/Jammu sociological scope).
   - **`chakraborty_2024` (`gaddi-dict-3892`, `3894`, `3905`, `3906` & `gaddi-voc-081`, `083`, `098`, `099`, `100`):** Reassigned `hp_chamba_bharmaur` -> `jk_general` with `evidence_status: "needs_review"`, `verified: false` (cites an unstaged Tier 3 J&K cultural article for pan-Gaddi/Chamba heritage concepts such as *Manimahesh Kailash*, *madra*, and *dham*).
4. **Kumari et al. (2026) Assigned to `hp_chamba_bharmaur`:**
   - **Exclusive Section 1.1 citations (`gaddi-dict-3880` `घोमंतू`, `gaddi-voc-054` `पुहाल`, `gaddi-voc-055` `घोमंतू`, `gaddi-voc-056` `धार`):** Reassigned `hp_chamba_bharmaur` -> `comparative_unlocated` (`evidence_status: "needs_review"`), as Kumari et al. (2026) field-elicits Palampur Gaddi and Section 1.1 is general introductory ethnography (unstaged PDF).
   - **Multi-source Bharmauri + Kumari entries (`13` original `gaddi-dict-0967`..`1643` + `4` restored Exp 5 `3651`, `3652`, `3653`, `3664`):** Preserved `hp_chamba_bharmaur` for the primary Bharmauri headword (`grierson_1916` / `grierson_1928` / `census_2023_lsi`) and annotated each co-occurring `kumari_2026` attestation as a `[comparative Palampur cognate from Kumari 2026]`.

### Phase 5 — Translation Provenance (BL-04)
- Extended `Sense` dataclass in `src/gaddi/models.py` with `translation_provenance: Optional[Dict[str, str]]`.
- Reclassified all **1,581** remaining non-Grierson `source_attested` senses in `data/dictionary_multilingual.json` to `translation_status: "translation_equivalent"`, preserving all existing EN/HI/UR/AS/BN translations. Zero senses (`0 / 4,407`) now claim `source_attested` while carrying editorial AS/BN glosses.
- Populated explicit field-level `translation_provenance` across all **4,407** senses:
  - `original_headword` & `definition_en`: `"source_attested"` (when attested in a locally verified primary source), `"cited_unverified_source"` (when primary source PDF/text is unstaged), `"ethnobotanical_candidate_unverified"` (quarantined Radha candidates), or `"needs_review_erroneous_citation"` (`plsi_vol12_2014`).
  - `definition_hi`, `definition_ur`, `definition_as`, `definition_bn` (where non-empty): `"editorial_translation_equivalent"`.
- Added runtime validation guardrails (`GaddiValidator.validate_entry` in `src/gaddi/validator.py`) enforcing Census 2011/2023 separation, `plsi_vol12_2014` quarantine, and prohibiting `source_attested` on editorial AS/BN translations.

### Phase 6 — Expansion 6 & Ethnobotany Reconciliation
- Verified all **156** post-`gaddi-dict-3771` Grierson entries (`verified: false`, `translation_status: "translation_equivalent"`, `evidence_status: "documented_other_variety"`, `variety_id: "hp_chamba_bharmaur"`).
- Reconciled all **49** rows of `data/ethnobotanical_candidates_review.json` against the **45** `radha_2020` entries in `data/dictionary_multilingual.json`:
  - **43** candidates match `1:1` cleanly (`19` `documented_other_variety` + `24` `needs_review`).
  - **2** candidates (`sl_no 31` and `sl_no 45`, both *Ficus palmata Forssk.* / `फकुड़ा`) map to the quarantined duplicate pair `gaddi-dict-2459` and `gaddi-dict-2473` (`needs_review`).
  - Exact **4** unrepresented candidates in `ethnobotanical_candidates_review.json` identified: `sl_no 11` *Polygonum aviculare L.* (`Badi tatod` / `बड़ी ततोद`), `sl_no 16` *Pyrus pashia Buch.-Ham. ex D.Don* (`Kainth` / `कैंथ`), `sl_no 20` *Urtica dioica L.* (`Ain` / `आईन` — whereas `2449`/`2477` represent *Urtica hyperborea* / *Girardinia diversifolia*), and `sl_no 27` *Adiantum capillus-veneris L.* (`Ghandli` / `घांदली`).
- Preserved default quarantine behavior excluding all `768` (`dm`) + `10` (`voc`) = `778` `needs_review` entries from default public APIs.

### Phase 7 — IPA & Takri Field Cleanliness
- Confirmed `0` entries in any JSON dataset (`dm`, `du`, `ljk`, `voc`, `lc`) contain fabricated/historical `lemma_takri`; programmatic `transliterate_with_provenance(..., to_script="takri")` explicitly flags output as algorithmically generated and non-source-attested.
- Audited `lemma_ipa` across all datasets: preserved broad/phonemic source transcriptions in `original_transcription` and cleared genuinely non-IPA strings (LSI broad ASCII like `swah`, `toRna`, `"near"`, English plant spellings like `Jangli palak`, `Khod`, Bailey capitals like `Bharukkh`, Zoller/Jambu IAST macrons like `axō`, raw Grierson strings like `agiih`, `Mkardl`, `pañj`) from `lemma_ipa`:
  - `dictionary_multilingual.json`: `2,617` cleared (`10` ASCII `:` normalized to `ː` in IPA words; `0` missing `original_transcription`), leaving **1,329** genuine IPA `lemma_ipa` values.
  - `dictionary_unified.json`: `1,117` cleared (`3` ASCII `:` normalized).
  - `vocabulary.json`: `1` cleared (`gaddi-voc-066` `bo:nkru`; `3` ASCII `:` normalized in IPA forms `mənd͡ʒɑː`, `kɑːɳi`, `drɑːtʰi`).
  - `lexicon_jk.json`: `1` ASCII `:` normalized (`jk-lex-00097` `saːliː`; Dar & Sheikh 2022 phonemic forms preserved).

---

## 3. Remaining Unresolved Records (Requires Primary Inspection Before Promotion)

1. **735 General Kangri Entries (`comparative_unlocated` / `needs_review`):** Documented in `LSI_HIMACHAL_PRADESH.pdf` Ch. 2 (Kangri) & Ch. 6 (Kangri column), not Palampur Gaddi (`hp_kangra_palampur`). Remain quarantined until comparative linguistic arbitration determines which items (if any) belong in comparative Western Pahari vs. Palampur Gaddi.
2. **11 Active `plsi_vol12_2014` Quarantined Records (`2` `dm`, `2` `voc`, `7` cultural/oral):** Require consultation of PLSI Vol. 11 (*The Languages of Himachal Pradesh*, Ch. 7) to establish genuine volume, year, and page numbers.
3. **45 Radha/Thakur `radha_2020` Entries (`26` `needs_review`, incl. `2459`/`2473` *Ficus palmata*, `+ 19` `documented_other_variety`) + 4 Absent Candidates (`sl_no 11, 16, 20, 27`):** Await staging of `PMC7054805` XML/PDF and Chamba vs. Kangra locality verification.
4. **Unstaged Tier 1/2/3 Primary Texts:** `grierson_1916`, `grierson_1928`, `bailey_1908`, `kumari_2026` (full monograph PDF), `mehta_2019`, `shashi_1977`, `zoller_2023`, `kumar_2019`, `chandar_2024`, `chakraborty_2024`, `nirmohi_duggar`, `jkaacl_archive`. All attestations from unstaged works remain `verified: false`.

---

## 4. Verification Results (Post-Final-Edit)

- `python -m pytest -q --tb=short`: **200 passed** (`0` failed) across all 20 test modules (including new v1.1.0 vocabulary and SQLite/FTS5 tests in `tests/test_database_fts5_and_v110.py`).
- `python -m gaddi.cli sync --check`: **100% synchronized** between `data/` and `src/gaddi/resources/`.
- `python -m gaddi.cli validate`: **0 blocking errors** across all collections.
- *(Note: Subsequent v1.1.0 Chapter 2 Bharmauri expansion added 2 verified entries `gaddi-dict-4351` / `4352` and paired unified entries `gaddi-uni-01972` / `01973`, bringing final totals to `4,352` raw / `3,584` accepted / `4,409` senses / `1,927` unified; see `docs/V1_1_0_RELEASE_REPORT.md`.)*
