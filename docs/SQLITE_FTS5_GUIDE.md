# Gaddi Language Library — SQLite & FTS5 Guide (`v1.1.0`)

**Module:** `src/gaddi/database.py`  
**Default Database Path:** `data/gaddi.db` (in repository checkout) or packaged `gaddi/resources/gaddi.db` (in wheel installs)

---

## 1. Architecture & Design Principles

1. **Canonical JSON Remains Authoritative:** The relational SQLite database is generated deterministically from the canonical JSON datasets (`varieties.json`, `sources.json`, and the 6 canonical lexical datasets). Building or rebuilding the database never modifies canonical JSON files.
2. **Default Quarantine Enforcement:** Every indexed entry carries an `is_quarantined` flag (`1` for `needs_review`, `disputed`, `unverified_lead`, `community_submitted_unverified`, `needs_manual_review`; `0` otherwise). Ordinary `search`, `lookup_exact`, and `get_by_id` filter `is_quarantined = 0` unless `include_unverified=True` (or `--include-unverified`) is passed explicitly.
3. **Sync Verification:** The `meta` table records `canonical_digest` (SHA-256 across all canonical JSON files). Opening `GaddiDatabase(..., check_sync=True)` raises `DatabaseNotFoundError` if the `.db` file is missing or `DatabaseOutOfSyncError` if any canonical JSON input changed after the DB was built.
4. **Optionality:** Standard JSON-backed `GaddiDictionary` methods work even without a built `.db` file; SQLite/FTS5 methods (`open_database`, `search_sqlite`, `gaddi db ...`) are opt-in indexed queries.

---

## 2. Relational Schema & Indexes

`PRAGMA foreign_keys = ON` is enabled on every connection.

- **`meta (key PK, value)`:** `schema_version` (`1.1.0`), `library_version`, `canonical_digest`, entry/sense/attestation totals.
- **`varieties (id PK, name, region_type, state_ut, district, is_jk_variety, description)`**
- **`sources (id PK, title, authors_json, year, publisher, isbn, doi, url, license, variety_id, credibility_tier, is_jk_primary, evidence_type, notes)`**
- **`entries (id PK, dataset, lemma_devanagari, lemma_ipa, lemma_perso_arabic, lemma_takri, original_transcription, normalized_headword, variety_id FK->varieties.id, part_of_speech, gender, evidence_status, is_quarantined, domain, homonym_index, comparative_notes, editorial_notes, metadata_json)`**
- **`senses (id PK, entry_id FK->entries.id ON DELETE CASCADE, sense_index, definition_en, definition_hi, definition_ur, definition_as, definition_bn, semantic_field, translation_status, translation_provenance_json)`**
- **`attestations (id PK, entry_id FK->entries.id ON DELETE CASCADE, source_id FK->sources.id, page_or_section, source_spelling, context, transcription_raw, verified)`**

Indexed B-tree columns include `entries(dataset)`, `entries(lemma_devanagari)`, `entries(original_transcription)`, `entries(normalized_headword)`, `entries(variety_id)`, `entries(evidence_status)`, `entries(is_quarantined)`, `entries(domain)`, `entries(part_of_speech)`, `senses(entry_id)`, `attestations(entry_id)`, and `attestations(source_id)`.

---

## 3. FTS5 Virtual Table (`entries_fts`) & Ranking

`entries_fts` uses **`tokenize='unicode61 remove_diacritics 0'`** so Devanagari vowel matras (`ा`, `ि`, `ी`, `ु`, `ू`, `े`, `ै`, `ो`, `ौ`, `ं`, `ँ`, `्`), Perso-Arabic script marks, Assamese, Bengali, and IPA diacritics are preserved accurately instead of being stripped.

### Searchable Fields
- `lemma_devanagari` (BM25 weight `10.0`)
- `original_transcription` (weight `8.0`)
- `normalized_headword` (weight `7.0`)
- `lemma_perso_arabic` (weight `6.0`), `definition_en` (weight `6.0`)
- `lemma_ipa` (weight `5.0`), `definition_hi` (`4.5`), `definition_ur` (`4.5`), `definition_as` (`3.5`), `definition_bn` (`3.5`), `semantic_field` (`1.5`)
- Unindexed metadata columns: `entry_id`, `dataset`, `is_quarantined`

Results are ordered deterministically by `bm25(entries_fts, ...) ASC, e.id ASC`.

---

## 4. Documented Limitations

- **No Automatic Morphological Stemming:** `unicode61` performs Unicode tokenization and Latin case-folding only; it does **not** inflect or stem Gaddi verbs/nouns or fold Indo-Aryan orthographies automatically.
- **No Transliteration or Fuzzy Edit-Distance Matching inside FTS5:** Searching in Roman script matches Roman/IPA/English text rather than Devanagari lemmas (use `gaddi.transliterate` or `GaddiDictionary.lookup` for cross-script transliteration matching).
- **Diacritic Sensitivity (`remove_diacritics 0`):** IAST diacritics such as `ā` vs. `a` remain distinct tokens unless matched via `original_transcription` or prefix search (`prefix=True`).

---

## 5. CLI & Python Usage

```bash
# Build or rebuild deterministically from canonical JSON
gaddi db build

# Check existence, foreign keys, FTS5 integrity, and canonical SHA-256 sync
gaddi db check

# Inspect database counts
gaddi db stats

# Search (excludes quarantined records by default)
gaddi db search "transplant"
gaddi db search "घिर" --prefix
gaddi db search "پانی" --lang ur
gaddi db search "Palak" --include-unverified
```

```python
import gaddi

results = gaddi.search_database("transplant")
exact = gaddi.lookup_database("सब", dataset="multilingual")
stats = gaddi.get_database_stats()
```
