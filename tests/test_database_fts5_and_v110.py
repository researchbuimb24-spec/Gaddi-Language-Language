"""Regression tests for v1.1.0 vocabulary additions and SQLite + FTS5 integration."""

import json
import shutil
import sqlite3
from pathlib import Path

import pytest

import gaddi
from gaddi.cli import cmd_db
from gaddi.database import (
    CANONICAL_LEXICAL_DATASETS,
    DatabaseNotFoundError,
    DatabaseOutOfSyncError,
    GaddiDatabase,
    build_database,
    check_database_sync,
)
from gaddi.dictionary import GaddiDictionary, UNVERIFIED_EVIDENCE_STATUSES

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"


# =============================================================================
# Phase 1: v1.1.0 Vocabulary Expansion Tests
# =============================================================================


def test_v110_new_entries_unique_provenance_and_no_fabrication():
    """Verify new v1.1.0 Ch.2 Bharmauri entries have unique IDs, verified citations, and clean provenance."""
    all_ids = set()
    for _, fname in CANONICAL_LEXICAL_DATASETS:
        rows = json.loads((DATA_DIR / fname).read_text(encoding="utf-8"))
        for r in rows:
            assert r["id"] not in all_ids, f"Duplicate entry ID across canonical JSONs: {r['id']}"
            all_ids.add(r["id"])

    d = GaddiDictionary()
    for eid, exp_deva, exp_orig, exp_gloss, exp_page in [
        ("gaddi-dict-4351", "घिरणा फिरणा", "ghirna fhirna", "transplant", "p. 105"),
        ("gaddi-dict-4352", "गैरा माँस", "gayra mãs", "beef", "p. 81"),
    ]:
        e = d.get_multilingual_by_id(eid)
        assert e is not None
        assert e.lemma_devanagari == exp_deva
        assert e.original_transcription == exp_orig
        assert e.variety_id == "hp_chamba_bharmaur"
        assert e.evidence_status == "documented_other_variety"
        assert e.lemma_ipa is None
        assert e.lemma_takri is None
        assert e.attestations[0].source_id == "census_2023_lsi"
        assert exp_page in e.attestations[0].page_or_section
        assert e.attestations[0].verified is True
        s = e.senses[0]
        assert s.definition_en == exp_gloss
        assert s.translation_status == "translation_equivalent"
        assert s.translation_provenance["original_headword"] == "source_attested"
        assert s.translation_provenance["definition_en"] == "source_attested"
        assert s.translation_provenance["definition_as"] == "editorial_translation_equivalent"
        assert s.translation_provenance["definition_bn"] == "editorial_translation_equivalent"

    # Also verify paired entries in unified dictionary
    uni_ids = {e.id: e for e in d.get_unified_entries()}
    assert "gaddi-uni-01972" in uni_ids
    assert "gaddi-uni-01973" in uni_ids


# =============================================================================
# Phase 2 & 3: SQLite Build, Sync, Constraints, Search, & Quarantine Tests
# =============================================================================


def test_sqlite_build_determinism_and_counts(tmp_path: Path):
    """Database builds deterministically from canonical JSON and tracks all records."""
    db1_path = tmp_path / "gaddi_1.db"
    db2_path = tmp_path / "gaddi_2.db"

    res1 = build_database(db_path=db1_path, data_dir=DATA_DIR, sync_packaged_copy=False)
    res2 = build_database(db_path=db2_path, data_dir=DATA_DIR, sync_packaged_copy=False)

    assert res1["canonical_digest"] == res2["canonical_digest"]
    assert res1["total_entries"] == res2["total_entries"] == 6539
    assert res1["accepted_entries"] == res2["accepted_entries"] == 5761
    assert res1["quarantined_entries"] == res2["quarantined_entries"] == 778
    assert res1["total_senses"] == res2["total_senses"] == 6668
    assert res1["total_attestations"] == res2["total_attestations"] == 7504

    db1 = GaddiDatabase(db_path=db1_path, data_dir=DATA_DIR)
    db2 = GaddiDatabase(db_path=db2_path, data_dir=DATA_DIR)
    assert db1.get_stats()["by_dataset"] == db2.get_stats()["by_dataset"]


def test_sqlite_unicode_multilingual_exact_prefix_and_safety(tmp_path: Path):
    """Verify FTS5 search across Devanagari, Roman, EN, HI, UR, Perso-Arabic, AS, BN, prefix & punctuation."""
    db_path = tmp_path / "gaddi.db"
    build_database(db_path=db_path, data_dir=DATA_DIR, sync_packaged_copy=False)
    db = GaddiDatabase(db_path=db_path, data_dir=DATA_DIR)

    # Devanagari search & exact lookup
    assert any(e.id == "gaddi-dict-4351" for e in db.search("घिरणा"))
    exact_sub = db.lookup_exact("सब", dataset="multilingual")
    assert len(exact_sub) >= 1 and exact_sub[0].lemma_devanagari == "सब"

    # Roman transcription search
    assert any(e.id == "gaddi-dict-4351" for e in db.search("ghirna"))

    # Multilingual fields: EN, HI, UR, Perso-Arabic, AS, BN
    assert any(e.id == "gaddi-dict-4352" for e in db.search("beef", lang="en"))
    assert any(e.id == "gaddi-dict-4352" for e in db.search("गोमांस", lang="hi"))
    assert len(db.search("پانی", lang="ur")) >= 1
    assert len(db.search("کھڈے", lang="gaddi", dataset="jk_cultural")) >= 1
    assert len(db.search("ঘোঁৰা", lang="as", dataset="multilingual")) >= 1
    assert len(db.search("জল", lang="bn", dataset="multilingual")) >= 1

    # Prefix search
    pref_res = db.search("transpl", prefix=True)
    assert any(e.id == "gaddi-dict-4351" for e in pref_res)

    # Empty & punctuation/injection queries never crash and return []
    for bad in ("", "   ", "???", "(water) OR NOT *", '"""', "---"):
        assert db.search(bad) == []

    # Deterministic BM25 ranking check across repeated runs
    r1 = [e.id for e in db.search("water", dataset="multilingual", limit=15)]
    r2 = [e.id for e in db.search("water", dataset="multilingual", limit=15)]
    assert r1 == r2 and len(r1) >= 5


def test_sqlite_quarantine_and_explicit_opt_in(tmp_path: Path):
    """Quarantined records (Radha needs_review, Kangri unlocated, PLSI Vol. 12, etc.) stay hidden by default."""
    db_path = tmp_path / "gaddi.db"
    build_database(db_path=db_path, data_dir=DATA_DIR, sync_packaged_copy=False)
    db = GaddiDatabase(db_path=db_path, data_dir=DATA_DIR)

    # Default search/lookup/get_by_id exclude needs_review
    assert db.search("Palak") == []
    assert db.lookup_exact("जंगली पालक") == []
    assert db.get_by_id("gaddi-dict-2433") is None
    assert db.get_by_id("gaddi-dict-2872") is None  # Kangri comparative_unlocated
    assert db.get_by_id("gaddi-dict-3895") is None  # PLSI Vol. 12

    # Explicit opt-in surfaces quarantined entries with full provenance & citations
    unver_palak = db.search("Palak", include_unverified=True)
    assert any(e.id == "gaddi-dict-2433" for e in unver_palak)
    kangri = db.get_by_id("gaddi-dict-2872", include_unverified=True)
    assert kangri is not None and kangri.attestations[0].source_id == "census_2023_lsi"

    # Inject every remaining UNVERIFIED_EVIDENCE_STATUSES into a copied data_dir and verify default exclusion
    copy_dir = tmp_path / "canon_copy"
    shutil.copytree(DATA_DIR, copy_dir)
    dm_copy = json.loads((copy_dir / "dictionary_multilingual.json").read_text(encoding="utf-8"))
    for idx, status in enumerate(sorted(UNVERIFIED_EVIDENCE_STATUSES)):
        dm_copy.append(
            {
                "id": f"gaddi-dict-test-{idx}",
                "lemma_devanagari": "परीक्षाशब्द",
                "variety_id": "hp_chamba_bharmaur",
                "part_of_speech": "noun",
                "evidence_status": status,
                "senses": [{"sense_index": 1, "definition_en": f"quarantineprobe_{status}"}],
                "attestations": [{"source_id": "census_2023_lsi", "page_or_section": "test"}],
            }
        )
    (copy_dir / "dictionary_multilingual.json").write_text(
        json.dumps(dm_copy, ensure_ascii=False), encoding="utf-8"
    )
    q_db_path = tmp_path / "q.db"
    build_database(db_path=q_db_path, data_dir=copy_dir, sync_packaged_copy=False)
    q_db = GaddiDatabase(db_path=q_db_path, data_dir=copy_dir)
    for status in UNVERIFIED_EVIDENCE_STATUSES:
        assert q_db.search(f"quarantineprobe_{status}") == []
        assert len(q_db.search(f"quarantineprobe_{status}", include_unverified=True)) == 1


def test_sqlite_foreign_keys_sync_errors_and_api_parity(tmp_path: Path):
    """Foreign keys enforced; missing & stale DB raise clear errors; JSON & SQLite agree."""
    missing = tmp_path / "nonexistent.db"
    with pytest.raises(DatabaseNotFoundError):
        GaddiDatabase(db_path=missing, data_dir=DATA_DIR)

    # Copy canonical JSON dir and tamper after DB build -> DatabaseOutOfSyncError
    copy_dir = tmp_path / "data_copy"
    shutil.copytree(DATA_DIR, copy_dir)
    db_path = tmp_path / "synced.db"
    build_database(db_path=db_path, data_dir=copy_dir, sync_packaged_copy=False)
    assert check_database_sync(db_path=db_path, data_dir=copy_dir)["is_synced"] is True

    # Enforce PRAGMA foreign_keys = ON rejects invalid variety_id / orphan sense
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA foreign_keys = ON;")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute(
            "INSERT INTO senses (entry_id, sense_index, definition_en) VALUES (?, ?, ?)",
            ("does-not-exist", 1, "bad fk"),
        )
    conn.close()

    # Mutate canonical JSON -> sync check must fail and GaddiDatabase must raise DatabaseOutOfSyncError
    voc_path = copy_dir / "vocabulary.json"
    voc_data = json.loads(voc_path.read_text(encoding="utf-8"))
    voc_data[0]["editorial_notes"] = "tampered for sync test"
    voc_path.write_text(json.dumps(voc_data, ensure_ascii=False), encoding="utf-8")

    assert check_database_sync(db_path=db_path, data_dir=copy_dir)["is_synced"] is False
    with pytest.raises(DatabaseOutOfSyncError):
        GaddiDatabase(db_path=db_path, data_dir=copy_dir, check_sync=True)

    # JSON vs SQLite parity on default repo canonical data
    d = GaddiDictionary()
    json_apple = {e.id for e in d.search_multilingual("apple")}
    sqlite_apple = {e.id for e in d.search_sqlite("apple", dataset="multilingual", limit=100)}
    assert "gaddi-dict-0948" in json_apple and "gaddi-dict-0948" in sqlite_apple


def test_cli_db_commands(tmp_path: Path, capsys):
    """CLI `gaddi db build/check/stats/search` commands work end-to-end with quarantine."""
    db_file = tmp_path / "cli_gaddi.db"

    assert cmd_db("build", output=str(db_file), no_sync_packaged=True, json=True) == 0
    built = json.loads(capsys.readouterr().out)
    assert built["total_entries"] == 6539

    assert cmd_db("check", path=str(db_file), json=True) == 0
    chk = json.loads(capsys.readouterr().out)
    assert chk["is_synced"] is True

    assert cmd_db("stats", path=str(db_file), json=True) == 0
    st = json.loads(capsys.readouterr().out)
    assert st["accepted_entries"] == 5761 and st["quarantined_entries"] == 778

    assert cmd_db("search", query="Palak", path=str(db_file), json=True) == 0
    assert json.loads(capsys.readouterr().out) == []

    assert cmd_db("search", query="Palak", path=str(db_file), include_unverified=True, json=True) == 0
    res_unv = json.loads(capsys.readouterr().out)
    assert any(item["entry"]["id"] == "gaddi-dict-2433" for item in res_unv)

    # Missing DB CLI fails cleanly with exit code 1
    assert cmd_db("check", path=str(tmp_path / "missing.db")) == 1
    capsys.readouterr()
