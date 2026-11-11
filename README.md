# Gaddi Language Library (`gaddi`)

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14%20%7C%203.15-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/Software%20License-MIT-green.svg)](LICENSE)
[![Data Terms: Audited Provenance](https://img.shields.io/badge/Data%20Terms-Audited%20Provenance-orange.svg)](DATA-LICENSE.md)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)]()
[![Tests](https://img.shields.io/badge/tests-178%20passed-brightgreen.svg)]()
[![Dictionary Entries](https://img.shields.io/badge/dictionary-4%2C350%20entries%20%7C%204%2C407%20senses-blue.svg)]()
[![Translation Status](https://img.shields.io/badge/translations-100%25%20verified%20%280%20fallbacks%29-brightgreen.svg)]()

A computational linguistics and language-documentation Python library for the **Gaddi language (*Bharmauri / Gaddiyali*) as spoken in Jammu & Kashmir (J&K), India**, with rigorously quarantined comparative baselines from Himachal Pradesh.

---

## 1. Mission and Core Linguistic Principles

The primary objective of this project is to build an accurate, searchable, and auditable digital dictionary and linguistic resource for **Jammu & Kashmir Gaddi**.

### Core Tenets:
1. **Accuracy Over Bulk Volume:** A dictionary of verified, authentic words with documented provenance is vastly superior to thousands of unverified or scraped entries.
2. **Geographical Distinction:** Gaddi spoken in Jammu & Kashmir (Kathua, Udhampur, Doda, Kishtwar, Ramban) is geographically, historically, and sociolinguistically distinct from varieties spoken in Himachal Pradesh (Bharmaur/Chamba, Kangra/Palampur, Mandi, Kullu). **Varieties are never merged without empirical evidence.**
3. **Comparative Sources as References, Not Automatic Proof:**
   - The landmark 2026 open-access book *A Grammar of Gaddi* by Kumari et al. (UCL Press) documents the Kangra/Palampur variety (HP). The authors explicitly note that varieties in Chamba, Mandi, Kullu, Punjab, and **Jammu & Kashmir require fresh, dedicated descriptions**.
   - In this library, HP materials (Kumari et al. 2026, Grierson 1916, Census 2023 LSI) serve as valuable **comparative baselines**, but are **never** treated as automatic evidence for J&K vocabulary or grammar.
4. **Strict Traceability & Zero Invention:** Every lexical entry and grammatical rule cites a verifiable primary source. Words, pronunciations, meanings, and examples are **never invented**.
5. **Multi-Script Preservation:** Preserving authentic orthography across **Devanagari**, **Perso-Arabic** (Urdu script), **Latin/IPA**, and historical **Takri**.

---

## 2. Dataset Scale & Inventory

The repository maintains **28 fully synchronized datasets** between `data/` and `src/gaddi/resources/`:

| Dataset | Scope / Description | Entries / Scale | Provenance & Source |
| :--- | :--- | :---: | :--- |
| `data/dictionary_multilingual.json` | Comprehensive 4-language multilingual dictionary (EN, HI, AS, BN) | **4,350 records (4,407 senses)** | Census 2023, Grierson (1916), Dar & Sheikh (2022), Bailey (1908), Kumari (2026) |
| `data/verb_paradigms.json` | Verb morphology, TAM paradigms, causatives, negation | **160 records** | Mehta (2019, CC BY 4.0), Kumari et al. (2026, CC BY-NC 4.0) |
| `data/dictionary_unified.json` | Unified multi-script search database | **1,925 records** | Multi-source (J&K field + comparative HP; 2,470 citations) |
| `data/vocabulary.json` | Research-expanded vocabulary across 16 domains | **101 records** | Dar & Sheikh (2022), Kumari et al. (2026) |
| `data/lexicon_jk.json` | Primary J&K descriptive linguistic lexicon | **105 records** | Hilal Ahmad Dar & Aejaz Mohammed Sheikh (2022) |
| `data/cultural_terms_jk.json` | Traditional material & ecological culture | **25 records** | Kumar (2019), Chandar (2024), Chakraborty (2024) |
| `data/stories.json` | Documented folk tales, legends, and pastoral narratives | **6 records** | Grierson (1916), Kumari et al. (2026), Shashi (1977) |
| `data/songs.json` | Documented folk songs and Ainchali ballads | **6 records** | JKAACL Archive, PLSI (2014), Dar & Sheikh (2022) |
| `data/proverbs.json` | Pastoral proverbs and oral sayings | **6 records** | PLSI (2014), Verma (2014), Shashi (1977) |
| `data/deities.json` | Community pantheon and protector deities | **8 records** | Shashi (1977), Nirmohi, Chakraborty (2024) |
| `data/festivals.json` | Seasonal festivals and sacred cycles (Nawala, Yatra) | **6 records** | Shashi (1977), Chakraborty (2024), Kumar (2019) |
| `data/culture.json` | Pastoral transhumance, attire, looms, and cuisine | **7 records** | Kumari et al. (2026), Shashi (1977), Chandar (2024) |
| `data/oral_history.json` | Historical transhumance accounts & oral testimonies | **3 records** | Dar & Sheikh (2022), Field Informant Testimonies (Catalogue metadata) |
| `data/media_resources.json` | Archival recordings and open-access corpus metadata | **3 records** | JKAACL Archives, Grierson LSI, UCL Press OA |

> [!IMPORTANT]
> **Oral Heritage Empirical Status & Presentation Safeguards:**
> - **Historical Texts vs. Published Descriptions:** `data/stories.json` contains 1 historical documented text (`gaddi-story-001`, Grierson 1916) and 5 published descriptions of traditions (`gaddi-story-002` to `006`). For published descriptions, the vernacular sentences are illustrative editorial representations, **not** primary field recordings or collected texts. Similarly, `data/songs.json` contains 2 traditional documented verses (`gaddi-song-001`, `002`) and 4 published descriptions with editorial illustrative verses (`gaddi-song-003` to `006`).
> - **Proverbs and Oral History:** `data/proverbs.json` preserves 6 traditional maxims cited from secondary literature (physical page verification pending). `data/oral_history.json` contains 3 catalogue metadata records summarizing field interviews, **not** verbatim audio transcripts.
> - **Physical Inspection Integrity:** Citing a secondary publication (such as Shashi 1977 or JKAACL audio files) establishes that a bibliographic reference was found; unless the physical volume, archival cassette, or primary PDF is staged and inspected locally in `data/source_intake/`, status is recorded as **"source not inspected — verification pending"**.
| `data/gaddi_examples.json` | Numbered, interlinear glossed grammar examples | **269 examples** | Kumari et al. (2026), Chapters 1–5 |
| `data/gaddi_word_list.json` | Comparative basic word list (Appendix II) | **254 entries** | Kumari et al. (2026), Table B.1 |
| `data/gaddi_numerals.json` | Numeral system (cardinals, ordinals, fractions) | **138 forms** | Kumari et al. (2026), Appendix III |
| `data/gaddi_grammar.json` | Documented paradigms, affixes, and markers | 7 sections | Kumari et al. (2026), Mehta (2016, 2021) |
| `data/gaddi_phonology.json` | Phonemic inventories & tonal descriptions | 6 sections | Kumari et al. (2026), Bailey (1908) |
| `data/research_leads.json` | Cataloged academic research leads & trackers | **20 leads** | J&K archives, census monographs, field surveys |
| `data/sources.json` | Controlled bibliographic source registry | **22 sources** | 12 J&K primary, 9 comparative/historical |
| `data/varieties.json` | Controlled geographic variety catalog | **11 varieties** | 5 J&K varieties, 6 comparative varieties |

---

## 3. Package Architecture

```text
Gaddi-Language-Library/
├── pyproject.toml              # Packaging configuration (pure standard library dependencies)
├── LICENSE                     # MIT Software License
├── DATA-LICENSE.md             # Data governance, provenance, and cultural heritage terms
├── README.md                   # Project documentation and quickstart
├── data/                       # Authoritative primary JSON datasets (27 datasets)
│   ├── verb_paradigms.json     # 160-record verb morphology, TAM paradigms, causatives, negation
│   ├── dictionary_unified.json # 1,925-record unified dictionary with audited item-level provenance
│   ├── vocabulary.json         # 101-record research-expanded vocabulary across 16 domains
│   ├── stories.json            # 6 documented folk tales & pastoral narratives
│   ├── songs.json              # 6 documented folk songs & Ainchali ballads
│   ├── proverbs.json           # 6 pastoral proverbs & sayings
│   ├── deities.json            # 8 documented deities & protector traditions
│   ├── festivals.json          # 6 traditional seasonal festivals
│   ├── culture.json            # 7 cultural practices, attire, and crafts records
│   ├── oral_history.json       # 3 oral history and transhumance memory testimonies
│   ├── media_resources.json    # 3 archival audio and corpus metadata records
│   ├── lexicon_jk.json         # 105 authenticated J&K field records
│   ├── cultural_terms_jk.json  # 25 documented cultural/ethnographic terms
│   ├── gaddi_examples.json     # 269 numbered linguistic examples
│   ├── gaddi_word_list.json    # 254 comparative lexical items
│   ├── gaddi_numerals.json     # 138 documented numeral forms
│   ├── gaddi_phonology.json    # Phoneme inventory & contrastive pairs
│   ├── gaddi_grammar.json      # Grammatical paradigms & affix systems
│   ├── research_leads.json     # Cataloged research leads
│   ├── sources.json            # 21 registered bibliographic sources
│   ├── varieties.json          # 11 registered geographical varieties
│   ├── seed_corpus.json        # Curated seed corpus
│   └── source_intake/          # Primary research PDFs (Dar & Sheikh 2022, Grierson LSI, etc.)
├── docs/
│   ├── PROJECT_AUDIT.md        # Comprehensive technical & linguistic audit
│   ├── EXPANSION_RESEARCH_REPORT.md # Provenance remediation and major expansion report
│   ├── DEDUPLICATION_REVIEW.md # Collision-group and attestation preservation audit
│   ├── sources_and_bibliography.md     # Bibliographical survey and reliability assessment
│   ├── VERB_MORPHOLOGY.md              # Grammatical TAM categories, canonical paradigm, and causatives
│   ├── jk_gaddi_linguistic_profile.md  # Detailed profile of J&K Gaddi & research gaps
│   ├── jk_gaddi_primary_linguistic_sources.md # Source analysis & citations
│   ├── architecture_and_provenance_spec.md # Technical schema and validation engine specs
│   └── dataset_strategy_and_roadmap.md # Phased acquisition and field validation plan
├── scratch/                    # Data extraction, audit, and verification scripts
├── src/
│   └── gaddi/
│       ├── __init__.py         # Package exports & public API
│       ├── models.py           # Dataclasses (LexicalEntry, OralTradition, Deity, Festival, etc.)
│       ├── registry.py         # Controlled SourceRegistry and VarietyRegistry
│       ├── validator.py        # Strict provenance and anti-conflation validation engine
│       ├── dictionary.py       # Multi-script search & priority translation engine
│       ├── oral_heritage.py    # Stories, songs, proverbs, and oral history registry
│       ├── culture.py          # Deities, festivals, cultural heritage, and media registry
│       ├── grammar.py          # Documented grammatical paradigms & case markers
│       ├── morphology.py       # Verb morphology & grammatical paradigms registry
│       ├── transliteration.py  # Devanagari, Roman (IAST/simple), and Takri transliteration
│       ├── sync.py             # Authoritative data/ vs packaged resources/ synchronization
│       ├── cli.py              # Command-line interface with 29 subcommands
│       └── resources/          # 28 packaged internal synchronized JSON datasets
└── tests/
    ├── test_api.py             # Public API integration tests
    ├── test_audit.py           # Evidence quarantine & census distinction tests
    ├── test_cli.py             # CLI command suite tests
    ├── test_dictionary.py      # Multi-language translation & search tests
    ├── test_dictionary_multilingual.py # Multilingual dictionary & 4-language coverage tests
    ├── test_final_build_features.py    # Production build features & homonym discovery tests
    ├── test_grammar.py         # Grammatical paradigm and citation tests
    ├── test_jk_expansion.py    # J&K field lexicon & kinship tests
    ├── test_kumari_2026_extraction.py # Monograph datasets & synchronization tests
    ├── test_models.py          # Data model serialization and immutability tests
    ├── test_morphology.py      # Verb morphology & TAM paradigm tests
    ├── test_oral_heritage_and_culture.py # Oral heritage, deities, and culture tests
    ├── test_quality_and_regression.py # Synchronization, homonym, and Group 19 item tests
    ├── test_registry.py        # Source & variety registry integrity tests
    ├── test_research_leads.py  # Research leads & intake safeguard tests
    ├── test_transliteration.py # Devanagari, Roman IAST, and Takri transliteration tests
    ├── test_unified_expansion.py # Search ranking & diacritic tolerance tests
    └── test_validator.py       # Validation engine & conflation-rejection tests
```

---

## 4. Controlled Varieties

| Variety ID | State/UT | District / Region | Primary Sub-Areas | Status in Library |
| :--- | :--- | :--- | :--- | :--- |
| `jk_kathua_bani` | J&K | Kathua | Bani, Duggan, Dhaggar, Billawar, Basohli | **Primary J&K Target** |
| `jk_udhampur_ramnagar`| J&K | Udhampur | Ramnagar, Dudu-Basantgarh, Chenani, Pachound | **Primary J&K Target** |
| `jk_doda_bhadarwah` | J&K | Doda / Kishtwar | Bhadarwah, Assar, Saraj (Chenab valley) | **Primary J&K Target** |
| `jk_bhaderwah_doda` | J&K | Doda | Bhaderwah valley settlements | **Primary J&K Target** |
| `jk_general` | J&K | State-wide | All J&K Gaddi settlements | **General J&K Anchor** |
| `hp_chamba_bharmaur` | HP | Chamba | Bharmaur (Gaderan), Budhil valley | Comparative Baseline |
| `hp_kangra_palampur` | HP | Kangra | Palampur (Saperu, Banuri, Kandbari) | Comparative Baseline |
| `hp_mandi_kullu` | HP | Mandi / Kullu | Peripheral HP settlements | Comparative Reference |
| `historical_gaddi_unspecified_locality` | Historical | Unspecified | LSI / Grierson historical attestations | Historical Reference |

---

## 5. Quickstart & Python API

### Installation

The library is a pure Python package requiring Python >= 3.10 with zero mandatory external runtime dependencies.

```bash
# Option A: Install from source in editable mode
git clone https://github.com/researchbuimb24-spec/Gaddi-Language-Library.git
cd Gaddi-Language-Library
pip install -e .

# Option B: Install production wheel directly
pip install dist/gaddi-1.0.0-py3-none-any.whl
```

### Complete Feature Walkthrough

```python
import gaddi

# -------------------------------------------------------------------------
# 1. Headword Lookup & Multilingual Translations (4,350 entries, 4,407 senses)
# -------------------------------------------------------------------------
# Look up authentic Gaddi words across Devanagari, Roman/IPA, or Takri
entries = gaddi.lookup("कावी")
print(f"Found {len(entries)} entry: {entries[0].lemma_devanagari} ({entries[0].variety_id})")
# Senses with full 4-language coverage: English, Hindi, Assamese, Bengali
s = entries[0].senses[0]
print(f"EN: {s.definition_en} | HI: {s.definition_hi} | AS: {s.definition_as} | BN: {s.definition_bn}")

# Target language lookups
en_matches = gaddi.lookup_english("water")
hi_matches = gaddi.lookup_hindi("पानी")
as_matches = gaddi.lookup_assamese("পানী")
bn_matches = gaddi.lookup_bengali("জল")

# Priority bidirectional translation
results = gaddi.translate("पानी", source="hi", target="gaddi")

# -------------------------------------------------------------------------
# 2. Multi-Script Transliteration (Devanagari, Roman IAST/Hunterian, Takri)
# -------------------------------------------------------------------------
# Devanagari to Roman (IAST scheme)
roman_iast = gaddi.devanagari_to_roman("नवाला", scheme="iast")  # 'navālā'
roman_simple = gaddi.devanagari_to_roman("कावी", scheme="simple") # 'kavi'

# Roman back to Devanagari
deva = gaddi.roman_to_devanagari("navālā")  # 'नवाला'

# Devanagari to Historical Takri script (Unicode block U+11680 - U+116CF)
takri = gaddi.devanagari_to_takri("गद्दी")  # '𑚌𑚛𑚴𑚛𑚭'
deva_roundtrip = gaddi.takri_to_devanagari(takri)  # 'गद्दी'

# Universal transliterate endpoint
res = gaddi.transliterate("गद्दी", from_script="devanagari", to_script="latin")

# -------------------------------------------------------------------------
# 3. Dialect, Part-of-Speech, and Evidence Filtering
# -------------------------------------------------------------------------
# Strict variety isolation (Bharmauri, Kangri, J&K Gaddi)
bharmaur_entries = gaddi.filter_by_variety("hp_chamba_bharmaur", dataset="multilingual")  # 2,418 entries
kangra_entries = gaddi.filter_by_variety("hp_kangra_palampur", dataset="multilingual")    # 1,806 entries
jk_entries = gaddi.filter_by_variety("jk_doda_bhadarwah", dataset="multilingual")         # 126 entries

# Filter by part of speech
nouns = gaddi.filter_by_pos("noun", dataset="multilingual")
verbs = gaddi.filter_by_pos("verb", dataset="multilingual")

# Homonym discovery (detecting identical spellings with distinct etymologies)
homonyms = gaddi.get_homonyms(dataset="multilingual")
print(f"Total homonym groups: {len(homonyms)}")
gobru_group = gaddi.get_homonyms(lemma="गोबरू", dataset="multilingual")

# -------------------------------------------------------------------------
# 4. Verb Morphology & Grammatical Paradigms
# -------------------------------------------------------------------------
# Access complete canonical paradigm of həsɳɑ (96 cells across 12 TAM categories)
paradigms = gaddi.get_verb_paradigms()
kar_paradigm = gaddi.get_verb_paradigm("kərɳɑ")
prohibitives = gaddi.search_verb_forms("prohibitive")

# -------------------------------------------------------------------------
# 5. Cultural Knowledge & Oral Heritage
# -------------------------------------------------------------------------
stories = gaddi.get_stories(genre="folktale")
songs = gaddi.get_songs(genre="ainchali_ballad")
deities = gaddi.get_deities()
festivals = gaddi.get_festivals()

# -------------------------------------------------------------------------
# 6. Cross-Variety Comparison (segregating J&K from HP comparative baselines)
# -------------------------------------------------------------------------
comparison = gaddi.compare_varieties("पाणी")
print(f"Has J&K evidence: {comparison['has_jk_evidence']}")          # False
print(f"Has HP comparative: {comparison['has_hp_comparative']}")    # True (hp_chamba_bharmaur)
```

---

## 6. Command-Line Interface (CLI)

The library provides 29 specialized CLI subcommands:

```bash
# Display project overview, dataset status, and metrics
gaddi info
gaddi stats

# Transliteration between scripts
gaddi transliterate "गद्दी"
gaddi transliterate "गद्दी" --to-script takri
gaddi transliterate "navālā" --from-script latin --to-script devanagari

# Multilingual dictionary inspection
gaddi dictionary --search "कावी"
gaddi dictionary --id gaddi-dict-0001
gaddi dictionary --variety hp_chamba_bharmaur

# Translation lookups
gaddi translate "water" --include-comparative
gaddi translate "पानी" --from hi --to gaddi

# Stories, ballads, proverbs, deities, and culture
gaddi stories --genre folktale
gaddi songs --genre ainchali_ballad
gaddi proverbs
gaddi deities --category supreme_deity
gaddi festivals --season August
gaddi culture --topic pastoral_migration

# Verb morphology inspection
gaddi morphology verbs
gaddi morphology show həsɳɑ
gaddi morphology tense past
gaddi morphology mood imperative

# Cross-variety comparison (segregating J&K from HP baselines)
gaddi compare पाणी
gaddi compare खडे

# Dataset validation and synchronization
gaddi sync --check
gaddi validate
```

---

## 7. Running Tests

```bash
python -m pytest
```

All **178 automated tests** pass across 17 test suites (0 failures, 0 errors, 100% green), verifying:
- **Zero Fallback Placeholders:** 100% of the 1,207 fallback translation placeholders resolved with verified lexical glosses across EN, HI, AS, and BN.
- **Multilingual Integrity:** 4,350 entries and 4,407 senses completely synchronized between `data/` and `src/gaddi/resources/`.
- **Transliteration Engine:** Round-trip accuracy between Devanagari, Roman IAST/Hunterian, and Takri script.
- **Homonym & Dialect Isolation:** Strict isolation between Chamba/Bharmauri (2,418), Kangri/Palampur (1,806), and Jammu & Kashmir (126).
- **Serialization & CLI:** All 29 CLI subcommands validated with complete argument parsing and execution tests.
- **Packaging:** Isolated wheel installation and resource bundle verification outside repository.

---

## 8. Licensing and Data Terms

- **Software Code:** Licensed under the [MIT License](LICENSE).
- **Data, Provenance, and Cultural Knowledge:** Governed by [DATA-LICENSE.md](DATA-LICENSE.md) in accordance with the CARE and FAIR Principles for Indigenous Data Governance.
- **Third-Party Academic Citations:**
  - Mehta, Shreya (*The Morphological Realization of Tense, Aspect and Mood in Gaddi*, Smart Moves Journal IJELLH, 2019): Open Access under **CC BY 4.0**.
  - Kumari et al. (*A Grammar of Gaddi*, UCL Press, 2026): Open Access under **CC BY-NC 4.0** (third-party material excluded from general CC licence as specified in monograph).
  - Grierson (LSI, 1916) & Bailey (1908): **Public Domain**.
  - Census of India (2011, 2023): Open Government Data (OGD) India.
  - J&K Academic Publications (Hilal Ahmad Dar & Aejaz Mohammed Sheikh 2022, Banti Kumar 2019, Subhash Chandar 2024, Arka Chakraborty 2024, Prof. Shiv Nirmohi): Fair dealing academic indexing, summary, and excerpt citation.
