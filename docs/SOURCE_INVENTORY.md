# Gaddi Language Library — Complete Source Inventory & Evidence Policy

**Workspace:** `C:\Users\Hp\Downloads\Gaddi-Language-Language-main`  
**Audit Date:** 2026-12-18  
**Registered Sources:** 26 (`data/sources.json`)  
**Local Intake Directory:** `data/source_intake/`

---

## 1. Local `data/source_intake/` Holdings (Directly Inspectable Primary Files)

Only the following files are physically present in `data/source_intake/`:

| File Name | Size (Bytes) | Linked Source ID(s) | Scope & Inspectability |
| :--- | :---: | :--- | :--- |
| `dar_sheikh_2022.pdf` | 326,303 | `dar_sheikh_2022` | **Full PDF inspectable.** *Aligarh Journal of Linguistics*, Vol. 11 (2021–2022), pp. 245–258. Bhaderwah/Doda (J&K) Gaddi sociolinguistics, calendar, numerals, and kinship tables (IPA only; no Devanagari). |
| `LSI_HIMACHAL_PRADESH.pdf` | 14,905,343 | `census_2023_lsi` | **Full PDF inspectable.** ORGI (2023) *Linguistic Survey of India: Himachal Pradesh*. Covers Bharmauri/Gaddi (Ch. 2, pp. 58–119), Kangri (Ch. 2, pp. 235–282), and Comparative Lexicon (Ch. 6, pp. 1077–1100). |
| `jambu_gaddi_raw.json` | 494,769 | `jambu_cdial_gaddi` *(secondary index)* | **Full JSON inspectable.** 1,118 secondary aggregator records referencing Kumari (2026), Census 2023, Grierson (1928), Zoller (2023), and CDIAL. Secondary index only; not independent primary fieldwork. |
| `jambu_ga_data.json` | 487 | `jambu_cdial_gaddi` | **Full JSON inspectable.** Small Jambu metadata file. |

> [!WARNING]
> Previous audit documents (`docs/sources_and_bibliography.md` Section 4, and pre-audit versions of `EXPANSION_6_REPORT.md` / `DICTIONARY_EXPANSION_AUDIT.md`) asserted that `grierson_lsi_vol9_pt4.txt`, `bailey_1908_northern_himalayas.txt`, and `A_Grammar_of_Gaddi.pdf` were locally deposited in `data/source_intake/`. **None of those three files exist in `data/source_intake/` in this workspace.**

---

## 2. Complete Inventory of All 26 Registered Sources (`data/sources.json`)

### 2.1 Primary Linguistic, Survey, Historical, and Ethnobotanical Sources

| Source ID | Author(s) | Publication Title | Year | Language / Dialect Covered | Local File (`data/source_intake/` or `data/`) | Relevant Pages / Sections Cited | Primary Text Inspectable Locally? | Current Verification Status |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `dar_sheikh_2022` | Hilal Ahmad Dar, Aejaz Mohammed Sheikh | *Gaddi Speech Community of Jammu and Kashmir: The Self-Claimed Descendants of Lord Shiva* (*Aligarh Journal of Linguistics*, Vol. 11) | 2022 | J&K Gaddi (`jk_doda_bhadarwah` / `jk_bhaderwah_doda`) | `data/source_intake/dar_sheikh_2022.pdf` | pp. 245–258 (Tables 1–13) | **Yes** (Full PDF on disk) | **Locally Staged & Verified** (`105` `lexicon_jk.json`, `225` entries in `dm`, `105` in `du`, `46` in `vocabulary.json`) |
| `census_2023_lsi` | Language Division, ORGI (N. Gopalakrishnan, Ranjita Pattanaik) | *Linguistic Survey of India: Himachal Pradesh* | 2023 | HP Bharmauri/Gaddi (`hp_chamba_bharmaur`); Ch. 2 Kangri (`pp. 235–282`) & Ch. 6 Kangri (`pp. 1077–1088`) moved to `comparative_unlocated` (`needs_review`) | `data/source_intake/LSI_HIMACHAL_PRADESH.pdf` | Ch. 2 Bharmauri (pp. 58–119), Ch. 2 Kangri (pp. 235–282), Ch. 6 Lexicon (pp. 1077–1100) | **Yes** (Full PDF on disk) | **Locally Staged & Verified** (`2,329` entries in `dm`, `1,071` in `du`; 735 general Kangri records quarantined under `comparative_unlocated`) |
| `kumari_2026` | Preeti Kumari, Shreya Mehta, Anjali Nair, Anusuya Nayak, Yangchen Roy, Vyom Sharma | *A Grammar of Gaddi* (UCL Press, Vol. 5) | 2026 | Kangra/Palampur Gaddi (`hp_kangra_palampur`) | No PDF in `source_intake/`; structured extracts in `data/gaddi_*.json` (9 files) | Ch. 1–5 (pp. 1–116), App. I–III (Tables A.1–C.4, pp. 117–128), Refs (pp. 129–135) | **Partial** (Extracted tables/examples in `data/`; full PDF not staged) | **Extracted Datasets Present; Full PDF Unstaged** (`1,008` entries in `dm`, `548` in `du`, `254` `gaddi_word_list.json`, `269` `gaddi_examples.json`, `33` `verb_paradigms.json`) |
| `mehta_2019` | Shreya Mehta | *The Morphological Realization of Tense, Aspect and Mood in Gaddi* (*Smart Moves Journal IJELLH*, Vol. 7, Issue 7) | 2019 | Kangra/Palampur Gaddi (`hp_kangra_palampur`) | None (parsed into `data/verb_paradigms.json`) | pp. 927–943 (96-cell `həsɳɑ` paradigm + isolated examples) | **No** (PDF not staged locally) | **Unverified Pending Local Staging** (`24` in `dm`, `127` in `verb_paradigms.json`) |
| `mehta_2016` | Shreya Mehta | *Verbal Inflection in Gaddi: A Paradigm-Based Approach* (M.Phil. Diss., JNU) | 2016 | Kangra/Palampur Gaddi (`hp_kangra_palampur`) | None | Full M.Phil. thesis | **No** (Thesis not staged) | **Catalogue Reference Only** (`0` direct lexical attestations) |
| `mehta_2021` | Shreya Mehta | *Tense, Aspect, and Mood in Gaddi and Neighboring Himalayan Languages* (Ph.D. Diss., JNU) | 2021 | Kangra/Palampur Gaddi (`hp_kangra_palampur`) | None | Full Ph.D. thesis | **No** (Thesis not staged) | **Catalogue Reference Only** (`0` direct lexical attestations) |
| `grierson_1916` | Sir George Abraham Grierson | *Linguistic Survey of India*, Vol. IX, Part IV: *Specimens of the Pahari Languages and Gujuri* | 1916 | Chamba Bharmauri Gadi (`hp_chamba_bharmaur`) & Kangra/Dharmsala notes | None | pp. 791–818, 840–949 | **No** (Text/PDF not staged locally) | **Unverified Pending Local Staging; Exp 5 Misattributions Removed** (`270` in `dm`, `23` in `du`, `22` in `lexicon_comparative.json`, `1` story) |
| `grierson_1928` | Sir George Abraham Grierson | *Linguistic Survey of India*, Vol. I, Part II: *Comparative Vocabulary* | 1928 | Gadi (`hp_chamba_bharmaur`; form prefix `GADI-`) | Secondary index via `data/source_intake/jambu_gaddi_raw.json` | Comparative Vocabulary tables (`grierson-lsi1928[...]`) | **No** (1928 scan not staged locally) | **Unverified Pending Local Staging** (`276` in `dm`, `182` in `du`; separated from `grierson_1916`) |
| `bailey_1908` | Rev. Thomas Grahame Bailey | *The Languages of the Northern Himalayas: Being Studies in the Grammar of Twenty-Six Himalayan Dialects* (RAS, Vol. XII) | 1908 | Chamba Gadi & Kangra/Dharmsala border dialects (`comparative_historical`) | None | pp. 42–55 | **No** (Text/PDF not staged locally) | **Unverified Pending Local Staging** (`123` entries in `dm`) |
| `zoller_2023` | Claus Peter Zoller | *Indo-Aryan and the Linguistic History and Prehistory of North India* (Harrassowitz, *Neuindische Studien* 20) | 2023 | Comparative Western Pahari / Gaddi (`hp_chamba_bharmaur`) | Partial secondary refs in `jambu_gaddi_raw.json` | `zoller2023[...]` entries (`18.1`, `18.5`) | **No** (Monograph not staged locally) | **Bibliography Corrected; Full Text Unstaged** (`19` in `dm`) |
| `radha_2020` | Arti Thakur, Somvir Singh, Sunil Puri *(source_id `radha_2020` preserved for compatibility)* | *Exploration of Wild Edible Plants Used as Food by Gaddis—A Tribal Community of the Western Himalaya* (*The Scientific World Journal*, `10.1155/2020/6280153`, `PMC7054805`) | 2020 | HP Chamba & Kangra (`hp_chamba_bharmaur` / `hp_kangra_palampur`) | Candidate JSON extract only: `data/ethnobotanical_candidates_review.json` (49 items) | Tables 1–3 (49 species) | **No** (Article PDF/XML not staged locally) | **Bibliography Corrected; 26 Quarantined (`needs_review`)** (`45` in `dm`: `19` `documented_other_variety`, `26` `needs_review`; `4` absent candidates documented) |
| `jambu_cdial_gaddi` | Sir R. L. Turner (CDIAL 1966) / Aryaman Arora et al. (Jambu) | *Jambu: A Digital Comparative Dictionary of the Indo-Aryan Languages (Gaddi Reflexes)* | 2024 | Multi-source secondary index mapped to Bharmaur (`comparative_historical`) | `data/source_intake/jambu_gaddi_raw.json` (`1,118` records) | Secondary index of Kumari 2026, Census 2023, Grierson 1928, Zoller 2023, CDIAL | **Secondary Index Only** | **Secondary Aggregator (Must Resolve to Primary Sources)** (`29` in `dm`, `30` in `du`) |

### 2.2 Demographic, Ethnographic, Cultural, Folkloric & Research-Lead Sources

| Source ID | Author(s) | Publication Title | Year | Language / Dialect Covered | Local File | Relevant Pages / Sections Cited | Primary Text Inspectable? | Current Verification Status |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `census_2011` | ORGI, India | *Census of India 2011: Paper 1 of 2018 — Language: Mother Tongue (Table C-16)* | 2018 *(2011 Census)* | J&K state-wide (`jk_general`, 24,161 speakers) | None | Demographic Table C-16 only (`0` lexical attestations remaining after Census 2023 remediation) | **No** | **Demographic Reference Only (`0` lexical entries; 336 `dm` & 499 `du` misattributions moved to `census_2023_lsi`)** |
| `census_2011_c16` | ORGI, India | *Census of India 2011: Table C-16: Population by Mother Tongue* | 2018 | J&K state-wide (`jk_general`) | None | Table C-16 | **No** | **Demographic Reference Only** (`0` lexical entries) |
| `census_2011_st14` | ORGI, India | *Census of India 2011: Table ST-14 (Scheduled Tribes)* | 2013 | J&K districts (`jk_general`, 46,489 ST pop.) | None | Table ST-14 | **No** | **Demographic Reference Only** (`0` lexical entries) |
| `kumar_2019` | Dr. Banti Kumar, Pawan Kumar, Anoupa Devi | *The Gaddi Scheduled Tribe of Jammu & Kashmir: A Socio-Cultural Overview* | 2019 | Doda/Bhaderwah/Kathua (`jk_*`) | None | Ethnographic sections (*Hadwari*, *Khade*) | **No** (Paper PDF not staged) | **Unverified Pending Local Staging; Exp 5 Restored** (`14` in `dm`, `15` in `du`, `17` in `cultural_terms_jk.json`, `3` in `seed_corpus.json`, `1` proverb) |
| `chandar_2024` | Subhash Chandar | *Socio-cultural Analysis of Gaddi Tribe: A Sociological Study of Saraj Area in Jammu Region* (*IJFMR*, Vol. 6, Issue 1) | 2024 | Saraj, Doda (`jk_doda_bhadarwah`) | None | Section: Women's Ornaments; ethnographic text | **No** (Paper PDF not staged) | **Dialect Corrected (`jk_doda_bhadarwah`); Full Text Unstaged** (`3` in `dm`, `2` in `du`, `7` in `cultural_terms_jk.json`, `1` in `voc`) |
| `chakraborty_2024` | Arka Chakraborty | *Blessed by Lord Shiva: The Gaddi Tribe of Jammu and Kashmir* (J&K Arts Foundation) | 2024 | J&K Gaddi (`jk_general`) | None | Food Heritage, Manimahesh, Sacred Music, Nawala | **No** (Web article not staged) | **Dialect Corrected (`jk_general`); Unstaged** (`12` in `dm` [4 `needs_review`], `8` in `du`, `10` in `cultural_terms_jk.json`, `8` in `voc` [5 `needs_review`]) |
| `shashi_1977` | Dr. Shyam Singh Shashi | *The Gaddi Tribe of Himachal Pradesh: A Sociological Study* (Sterling Publishers) | 1977 | Chamba HP (`hp_chamba_bharmaur`) | None | pp. 28, 32–48, 55–88, 132–142 | **No** (Print monograph not staged) | **Unverified Pending Local Staging** (`9` in `dm`, `13` in `voc`, oral heritage/deities/festivals/culture) |
| `plsi_vol12_2014` | G. N. Devy, Omkar N. Koul | *People's Linguistic Survey of India, Vol. 12: The Languages of Jammu & Kashmir* (Orient Blackswan) | 2014 | J&K regional survey (`jk_general`; **omits Gaddi**) | None | Erroneous `p. 112–125` citations quarantined | **No** (Print volume not staged) | **Publication Mismatch Flagged (`needs_review`)** (Vol. 12 omits Gaddi; Gaddi is in **PLSI Vol. 11** HP; `2` in `dm`, `2` in `voc`, `7` heritage records flagged `needs_review`) |
| `nirmohi_duggar` | Prof. Shiv Nirmohi | *Saraz: Lok Aur Parampara* and *Duggar Ka Itihas* | 2012 | Jammu / Saraz (`jk_general`) | None | pp. 89, 95, 102 | **No** (Print books not staged) | **Unverified Lead** (`1` in `voc`, `3` in `seed_corpus.json`, `3` oral heritage) |
| `jkaacl_archive` | J&K Academy of Art, Culture and Languages | *Archive of Folk Songs, Anchli Ballads, and Tribal Performing Arts* | 2020 | J&K (`jk_general`) | None | Archive file `GAD-ANCH-01` | **No** (Audio/print archive not staged) | **Unverified Lead** (`1` in `voc`, `1` in `community_unverified.json`, `1` song, `1` media) |
| `kaul_2006` | Dr. Pritam Krishen Kaul | *Pahāṛī and Other Tribal Dialects of Jammu* (2 Vols., Eastern Book Linkers) | 2006 | Jammu Western Pahari (`jk_general`) | None | Vol. 1 survey; Vol. 2 Padri/Bhalesi/Cinali (no standalone Gaddi glossary) | **No** (Snippet view only; print not staged) | **Catalogue Reference Only** (`0` lexical entries) |
| `dar_2022_thesis` | Hilal Ahmad Dar (Supv. A. M. Sheikh) | *Phonological and Morphological Analysis of Gaddi Language: A Descriptive Study* (Ph.D. Diss., Univ. of Kashmir) | 2022 | Assar & Bhaderwah, Doda (`jk_bhaderwah_doda`) | None | 142 pp. (departmental holding) | **No** (Institutional repository; not staged) | **Institutional Inquiry Needed** (`0` lexical entries) |
| `dar_ahmad_2024` | Hilal Ahmad Dar, Zargar Adil Ahmad | *Kinship Analysis of Gaddi: A Sociolinguistic Study* | 2024 | Bhaderwah, Doda (`jk_bhaderwah_doda`) | None | Inaccessible in OA repositories | **No** (Not staged) | **Institutional Inquiry Needed** (`0` lexical entries) |
| `singh_kumar_2000` | K. K. Singh, Kaushal Kumar | *Ethnobotanical Wisdom of Gaddi Tribe in Western Himalaya* (Dehra Dun) | 2000 | Chamba HP (`hp_chamba_bharmaur`) | None | Print monograph (ISBN `8121102071`) | **No** (Print monograph not staged) | **Catalogue Reference Only** (`0` lexical entries) |

---

## 3. Standardized Evidence Policy

To prevent circular validation or conflation between primary attestation, editorial translation, dialectal scope, and unverified records, the library enforces a strict **two-tier classification** (`Entry.evidence_status` + `Sense.translation_status`):

### 3.1 Canonical Status Definitions (Required Governance Set)

| Status | Tier | Exact Operational Meaning | Exposure in Default Public APIs |
| :--- | :--- | :--- | :--- |
| **`source_attested`** | Sense (`translation_status`) | The headword **and** the cited target-language gloss are directly attested in an inspected primary source. **Prohibited** when Assamese (`definition_as`), Bengali (`definition_bn`), or other target-language fields are editorial/lexicographical transfers not present in the cited primary work. | Exposed only when parent entry is not quarantined |
| **`cross_source_supported`** | Sense (`translation_status`) | The headword-to-sense correspondence is independently corroborated across **two or more distinct primary sources** (not a secondary aggregator repeating a single primary source). | Exposed only when parent entry is not quarantined |
| **`translation_equivalent`** | Sense (`translation_status`) | The Gaddi headword and primary gloss are documented in a source, while one or more target-language translations (`hi`, `as`, `bn`, `ur`, etc.) are **editorial or bilingual-lexicon equivalents** rather than verbatim attestations in the primary text. | Exposed only when parent entry is not quarantined |
| **`documented_other_variety`** | Entry (`evidence_status`) | Lexeme is documented for a **non-J&K Gaddi variety** (primarily `hp_chamba_bharmaur` or `hp_kangra_palampur`) in modern/descriptive or ethnobotanical literature. Strictly segregated from J&K-only translation (`jk_only=True`). | Exposed in comparative/multilingual APIs; excluded from `jk_only=True` |
| **`comparative_only`** | Entry (`evidence_status`) | Historical, etymological, or descriptive comparative baseline (e.g., Grierson 1916/1928, Bailey 1908, Kumari 2026, Census HP) provided strictly for cross-dialect comparison; never treated as evidence for J&K Gaddi. | Excluded from `jk_only=True` and strict legacy `translate(from_lang=...)`; exposed in comparative search |
| **`needs_review`** | Entry (`evidence_status`) & Sense (`translation_status`) | Provisional, incomplete, column-shifted, or unverified candidate (e.g., unverified ethnobotanical plant names, uninspected secondary leads, unresolved translation ambiguity). | **Quarantined:** Excluded from **all** public APIs & CLI outputs by default; requires `include_unverified=True` / `--include-unverified` |
| **`disputed`** | Entry (`evidence_status`) | Record whose headword, gloss, source attribution, or dialect classification is actively contested or contradicted by primary evidence (e.g., cross-dialect misattributions awaiting primary arbitration). | **Quarantined:** Excluded from **all** public APIs & CLI outputs by default; requires `include_unverified=True` / `--include-unverified` |

### 3.2 Companion Statuses in `src/gaddi/models.py` (`EvidenceStatus`)
- **`verified_jk_lexical`**: Primary J&K descriptive linguistic fieldwork (currently restricted to `dar_sheikh_2022` under `jk_bhaderwah_doda` / `jk_doda_bhadarwah`). Included in default `jk_only=True` translation.
- **`jk_cultural_term` / `jk_place_or_ecological_term`**: Ethnographic, ritual, or ecological terms from J&K cultural studies (`kumar_2019`, `chandar_2024`, `chakraborty_2024`); isolated from strict `translate(from_lang=...)` unless `include_cultural=True`.
- **`unverified_lead` / `community_submitted_unverified` / `needs_manual_review`**: Quarantined alongside `needs_review` and `disputed` in `UNVERIFIED_EVIDENCE_STATUSES`.

### 3.3 Evidence Upgrade Rules
1. **No assumption-based upgrades:** An entry or sense may never be promoted out of `needs_review` or `disputed` without citing an inspected primary text staged in `data/source_intake/` (or verified open-access primary extraction with exact page/table/item coordinates).
2. **No editorial `source_attested` claims:** Bilingual glosses added by editors (`hi`, `as`, `bn`) must use `translation_equivalent` unless the target-language gloss is explicitly printed in the cited primary source.
3. **No cross-variety leakage:** Evidence for Himachal Pradesh varieties (`hp_chamba_bharmaur`, `hp_kangra_palampur`) or general Kangri must never be relabeled as `jk_*`, and J&K fieldwork (`dar_sheikh_2022`, `chandar_2024`, `chakraborty_2024`) must never be relabeled as `hp_chamba_bharmaur`.
