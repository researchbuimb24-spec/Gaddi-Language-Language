"""SQLite relational store and FTS5 full-text search index for the Gaddi Language Library.

The canonical JSON datasets remain the authoritative source of truth. This module
builds a reproducible SQLite database from those canonical JSON datasets with:
- Foreign-key constraints enforced (`PRAGMA foreign_keys = ON`)
- Normalized relational tables (`varieties`, `sources`, `entries`, `senses`, `attestations`, `meta`)
- An FTS5 virtual table (`entries_fts`) configured with `tokenize='unicode61 remove_diacritics 0'`
  to preserve Devanagari matras, Perso-Arabic script marks, Assamese, Bengali, and IPA diacritics
- Strict default quarantine exclusion for `UNVERIFIED_EVIDENCE_STATUSES`
- SHA-256 canonical digest tracking to detect out-of-sync databases
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from gaddi.dictionary import UNVERIFIED_EVIDENCE_STATUSES
from gaddi.models import Attestation, EvidenceStatus, LexicalEntry, Sense

SCHEMA_VERSION = "1.1.0"

CANONICAL_LEXICAL_DATASETS: Tuple[Tuple[str, str], ...] = (
    ("multilingual", "dictionary_multilingual.json"),
    ("unified", "dictionary_unified.json"),
    ("vocabulary", "vocabulary.json"),
    ("jk_lexical", "lexicon_jk.json"),
    ("jk_cultural", "cultural_terms_jk.json"),
    ("comparative", "lexicon_comparative.json"),
)

CANONICAL_REGISTRY_FILES: Tuple[str, ...] = (
    "varieties.json",
    "sources.json",
)

# Column order in entries_fts:
# entry_id (0), dataset (1), is_quarantined (2),
# lemma_devanagari (3), original_transcription (4), normalized_headword (5),
# lemma_ipa (6), lemma_perso_arabic (7), definition_en (8), definition_hi (9),
# definition_ur (10), definition_as (11), definition_bn (12), semantic_field (13)
FTS_COLUMN_WEIGHTS: Tuple[float, ...] = (
    0.0, 0.0, 0.0,
    10.0, 8.0, 7.0, 5.0, 6.0,
    6.0, 4.5, 4.5, 3.5, 3.5, 1.5,
)

LANG_FTS_COLUMNS: Dict[str, str] = {
    "en": "definition_en",
    "hi": "definition_hi",
    "ur": "definition_ur",
    "as": "definition_as",
    "bn": "definition_bn",
    "gaddi": "{lemma_devanagari original_transcription normalized_headword lemma_ipa lemma_perso_arabic}",
}

_PUNCT_STRIP_RE = re.compile(r'["\'()*+:^~\[\]{}<>!?.,;/\\|=]+')


class DatabaseNotFoundError(FileNotFoundError):
    """Raised when the requested Gaddi SQLite database file does not exist."""


class DatabaseOutOfSyncError(RuntimeError):
    """Raised when the SQLite database canonical digest does not match the canonical JSON files."""


def resolve_canonical_data_dir(data_dir: Optional[UnionPath] = None) -> Path:
    """Resolve authoritative JSON directory (repo `data/` if present, else packaged `resources/`)."""
    if data_dir is not None:
        return Path(data_dir)
    repo_data = Path(__file__).resolve().parents[2] / "data"
    if (repo_data / "dictionary_multilingual.json").exists():
        return repo_data
    return Path(__file__).resolve().parent / "resources"


def resolve_default_db_path(db_path: Optional[UnionPath] = None) -> Path:
    """Resolve default SQLite database location (`data/gaddi.db` in repo, else `resources/gaddi.db`)."""
    if db_path is not None:
        return Path(db_path)
    repo_root = Path(__file__).resolve().parents[2]
    if (repo_root / "data" / "dictionary_multilingual.json").exists():
        return repo_root / "data" / "gaddi.db"
    return Path(__file__).resolve().parent / "resources" / "gaddi.db"


UnionPath = os.PathLike | str


def compute_canonical_digest(data_dir: Optional[UnionPath] = None) -> str:
    """Compute a deterministic SHA-256 digest over all canonical JSON inputs indexed by the DB."""
    base = resolve_canonical_data_dir(data_dir)
    hasher = hashlib.sha256()
    filenames = list(CANONICAL_REGISTRY_FILES) + [fn for _, fn in CANONICAL_LEXICAL_DATASETS]
    for fname in sorted(filenames):
        fpath = base / fname
        if not fpath.exists():
            raise FileNotFoundError(f"Canonical JSON file missing: {fpath}")
        hasher.update(fname.encode("utf-8"))
        hasher.update(b"\0")
        hasher.update(fpath.read_bytes())
        hasher.update(b"\0")
    return hasher.hexdigest()


def sanitize_fts_tokens(query: str) -> List[str]:
    """Strip FTS5 operator syntax and punctuation while preserving Unicode scripts and combining marks."""
    cleaned = _PUNCT_STRIP_RE.sub(" ", query or "")
    tokens = []
    for raw in cleaned.split():
        tok = raw.strip("-_")
        if tok:
            tokens.append(tok)
    return tokens


def build_fts_match_expression(
    query: str,
    prefix: bool = False,
    lang: Optional[str] = None,
) -> Optional[str]:
    """Build a safe SQLite FTS5 MATCH expression, returning None for empty or punctuation-only queries."""
    tokens = sanitize_fts_tokens(query)
    if not tokens:
        return None

    col_prefix = ""
    if lang:
        norm_lang = lang.strip().lower()
        if norm_lang not in LANG_FTS_COLUMNS:
            raise ValueError(
                f"Unsupported language filter '{lang}'. Choose one of: {sorted(LANG_FTS_COLUMNS)}"
            )
        col_prefix = f"{LANG_FTS_COLUMNS[norm_lang]} : "

    parts: List[str] = []
    for tok in tokens:
        escaped = tok.replace('"', '""')
        term = f'"{escaped}"*' if prefix else f'"{escaped}"'
        parts.append(f"{col_prefix}{term}")
    return " ".join(parts)


def _create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE varieties (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            region_type TEXT,
            state_ut TEXT,
            district TEXT,
            is_jk_variety INTEGER NOT NULL,
            description TEXT
        );

        CREATE TABLE sources (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            authors_json TEXT NOT NULL,
            year TEXT,
            publisher TEXT,
            isbn TEXT,
            doi TEXT,
            url TEXT,
            license TEXT,
            variety_id TEXT,
            credibility_tier INTEGER,
            is_jk_primary INTEGER NOT NULL,
            evidence_type TEXT,
            notes TEXT
        );

        CREATE TABLE entries (
            id TEXT PRIMARY KEY,
            dataset TEXT NOT NULL,
            lemma_devanagari TEXT NOT NULL,
            lemma_ipa TEXT,
            lemma_perso_arabic TEXT,
            lemma_takri TEXT,
            original_transcription TEXT,
            normalized_headword TEXT,
            variety_id TEXT NOT NULL REFERENCES varieties(id),
            part_of_speech TEXT NOT NULL,
            gender TEXT,
            evidence_status TEXT NOT NULL,
            is_quarantined INTEGER NOT NULL,
            domain TEXT,
            homonym_index INTEGER,
            comparative_notes TEXT,
            editorial_notes TEXT,
            metadata_json TEXT NOT NULL
        );

        CREATE TABLE senses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_id TEXT NOT NULL REFERENCES entries(id) ON DELETE CASCADE,
            sense_index INTEGER NOT NULL,
            definition_en TEXT NOT NULL,
            definition_hi TEXT,
            definition_ur TEXT,
            definition_as TEXT,
            definition_bn TEXT,
            semantic_field TEXT,
            translation_status TEXT,
            translation_provenance_json TEXT,
            UNIQUE(entry_id, sense_index)
        );

        CREATE TABLE attestations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_id TEXT NOT NULL REFERENCES entries(id) ON DELETE CASCADE,
            source_id TEXT NOT NULL REFERENCES sources(id),
            page_or_section TEXT,
            source_spelling TEXT,
            context TEXT,
            transcription_raw TEXT,
            verified INTEGER
        );

        CREATE INDEX idx_entries_dataset ON entries(dataset);
        CREATE INDEX idx_entries_lemma_deva ON entries(lemma_devanagari);
        CREATE INDEX idx_entries_orig ON entries(original_transcription);
        CREATE INDEX idx_entries_norm ON entries(normalized_headword);
        CREATE INDEX idx_entries_variety ON entries(variety_id);
        CREATE INDEX idx_entries_evidence ON entries(evidence_status);
        CREATE INDEX idx_entries_quarantined ON entries(is_quarantined);
        CREATE INDEX idx_entries_domain ON entries(domain);
        CREATE INDEX idx_entries_pos ON entries(part_of_speech);
        CREATE INDEX idx_senses_entry ON senses(entry_id);
        CREATE INDEX idx_attestations_entry ON attestations(entry_id);
        CREATE INDEX idx_attestations_source ON attestations(source_id);

        CREATE VIRTUAL TABLE entries_fts USING fts5(
            entry_id UNINDEXED,
            dataset UNINDEXED,
            is_quarantined UNINDEXED,
            lemma_devanagari,
            original_transcription,
            normalized_headword,
            lemma_ipa,
            lemma_perso_arabic,
            definition_en,
            definition_hi,
            definition_ur,
            definition_as,
            definition_bn,
            semantic_field,
            tokenize='unicode61 remove_diacritics 0'
        );
        """
    )


def build_database(
    db_path: Optional[UnionPath] = None,
    data_dir: Optional[UnionPath] = None,
    sync_packaged_copy: bool = True,
) -> Dict[str, Any]:
    """Build or reproducibly rebuild the Gaddi SQLite + FTS5 database from canonical JSON files.

    Never modifies the canonical JSON datasets.
    """
    from gaddi import __version__

    src_dir = resolve_canonical_data_dir(data_dir)
    target_path = resolve_default_db_path(db_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    digest = compute_canonical_digest(src_dir)
    tmp_path = target_path.with_suffix(target_path.suffix + ".tmp")
    if tmp_path.exists():
        tmp_path.unlink()

    varieties_data = json.loads((src_dir / "varieties.json").read_text(encoding="utf-8"))
    sources_data = json.loads((src_dir / "sources.json").read_text(encoding="utf-8"))

    total_entries = 0
    accepted_entries = 0
    quarantined_entries = 0
    total_senses = 0
    total_attestations = 0

    conn = sqlite3.connect(str(tmp_path))
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA journal_mode = DELETE;")
        _create_schema(conn)

        with conn:
            conn.executemany(
                """
                INSERT INTO varieties (id, name, region_type, state_ut, district, is_jk_variety, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        v["id"],
                        v["name"],
                        v.get("region_type"),
                        v.get("state_ut"),
                        v.get("district"),
                        1 if v.get("is_jk_variety") else 0,
                        v.get("description"),
                    )
                    for v in varieties_data
                ],
            )

            conn.executemany(
                """
                INSERT INTO sources (
                    id, title, authors_json, year, publisher, isbn, doi, url,
                    license, variety_id, credibility_tier, is_jk_primary, evidence_type, notes
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        s["id"],
                        s["title"],
                        json.dumps(s.get("authors", []), ensure_ascii=False),
                        str(s.get("year")) if s.get("year") is not None else None,
                        s.get("publisher"),
                        s.get("isbn"),
                        s.get("doi"),
                        s.get("url"),
                        s.get("license"),
                        s.get("variety_id"),
                        s.get("credibility_tier"),
                        1 if s.get("is_jk_primary") else 0,
                        s.get("evidence_type"),
                        s.get("notes"),
                    )
                    for s in sources_data
                ],
            )

            for dataset_name, filename in CANONICAL_LEXICAL_DATASETS:
                raw_items = json.loads((src_dir / filename).read_text(encoding="utf-8"))
                for raw in raw_items:
                    entry = LexicalEntry.from_dict(raw)
                    is_q = 1 if entry.evidence_status in UNVERIFIED_EVIDENCE_STATUSES else 0
                    domain = (entry.metadata or {}).get("domain") or (
                        entry.senses[0].semantic_field if entry.senses else None
                    )

                    conn.execute(
                        """
                        INSERT INTO entries (
                            id, dataset, lemma_devanagari, lemma_ipa, lemma_perso_arabic,
                            lemma_takri, original_transcription, normalized_headword,
                            variety_id, part_of_speech, gender, evidence_status,
                            is_quarantined, domain, homonym_index, comparative_notes,
                            editorial_notes, metadata_json
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            entry.id,
                            dataset_name,
                            entry.lemma_devanagari,
                            entry.lemma_ipa,
                            entry.lemma_perso_arabic,
                            entry.lemma_takri,
                            entry.original_transcription,
                            entry.normalized_headword,
                            entry.variety_id,
                            entry.part_of_speech,
                            entry.gender,
                            entry.evidence_status,
                            is_q,
                            domain,
                            entry.homonym_index,
                            entry.comparative_notes,
                            entry.editorial_notes,
                            json.dumps(entry.metadata or {}, ensure_ascii=False, sort_keys=True),
                        ),
                    )
                    total_entries += 1
                    if is_q:
                        quarantined_entries += 1
                    else:
                        accepted_entries += 1

                    en_parts: List[str] = []
                    hi_parts: List[str] = []
                    ur_parts: List[str] = []
                    as_parts: List[str] = []
                    bn_parts: List[str] = []
                    sf_parts: List[str] = []

                    for sense in entry.senses:
                        conn.execute(
                            """
                            INSERT INTO senses (
                                entry_id, sense_index, definition_en, definition_hi,
                                definition_ur, definition_as, definition_bn, semantic_field,
                                translation_status, translation_provenance_json
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                entry.id,
                                sense.sense_index,
                                sense.definition_en,
                                sense.definition_hi,
                                sense.definition_ur,
                                sense.definition_as,
                                sense.definition_bn,
                                sense.semantic_field,
                                sense.translation_status,
                                json.dumps(sense.translation_provenance, ensure_ascii=False, sort_keys=True)
                                if sense.translation_provenance is not None
                                else None,
                            ),
                        )
                        total_senses += 1
                        if sense.definition_en:
                            en_parts.append(sense.definition_en)
                        if sense.definition_hi:
                            hi_parts.append(sense.definition_hi)
                        if sense.definition_ur:
                            ur_parts.append(sense.definition_ur)
                        if sense.definition_as:
                            as_parts.append(sense.definition_as)
                        if sense.definition_bn:
                            bn_parts.append(sense.definition_bn)
                        if sense.semantic_field:
                            sf_parts.append(sense.semantic_field)

                    for att in entry.attestations:
                        verified_int: Optional[int]
                        if att.verified is None:
                            verified_int = None
                        else:
                            verified_int = 1 if att.verified else 0
                        conn.execute(
                            """
                            INSERT INTO attestations (
                                entry_id, source_id, page_or_section, source_spelling,
                                context, transcription_raw, verified
                            ) VALUES (?, ?, ?, ?, ?, ?, ?)
                            """,
                            (
                                entry.id,
                                att.source_id,
                                att.page_or_section,
                                att.source_spelling,
                                att.context,
                                att.transcription_raw,
                                verified_int,
                            ),
                        )
                        total_attestations += 1

                    conn.execute(
                        """
                        INSERT INTO entries_fts (
                            entry_id, dataset, is_quarantined, lemma_devanagari,
                            original_transcription, normalized_headword, lemma_ipa,
                            lemma_perso_arabic, definition_en, definition_hi,
                            definition_ur, definition_as, definition_bn, semantic_field
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            entry.id,
                            dataset_name,
                            is_q,
                            entry.lemma_devanagari or "",
                            entry.original_transcription or "",
                            entry.normalized_headword or "",
                            entry.lemma_ipa or "",
                            entry.lemma_perso_arabic or "",
                            " | ".join(en_parts),
                            " | ".join(hi_parts),
                            " | ".join(ur_parts),
                            " | ".join(as_parts),
                            " | ".join(bn_parts),
                            " ".join(sf_parts),
                        ),
                    )

            meta_rows = [
                ("schema_version", SCHEMA_VERSION),
                ("library_version", __version__),
                ("canonical_digest", digest),
                ("total_entries", str(total_entries)),
                ("accepted_entries", str(accepted_entries)),
                ("quarantined_entries", str(quarantined_entries)),
                ("total_senses", str(total_senses)),
                ("total_attestations", str(total_attestations)),
                ("total_varieties", str(len(varieties_data))),
                ("total_sources", str(len(sources_data))),
            ]
            conn.executemany("INSERT INTO meta (key, value) VALUES (?, ?)", meta_rows)

        conn.execute("INSERT INTO entries_fts(entries_fts) VALUES('optimize');")
    finally:
        conn.close()

    if target_path.exists():
        target_path.unlink()
    tmp_path.replace(target_path)

    # Synchronize packaged resources/gaddi.db when building default repo data/gaddi.db
    packaged_synced = False
    if sync_packaged_copy and db_path is None:
        repo_root = Path(__file__).resolve().parents[2]
        repo_data_db = repo_root / "data" / "gaddi.db"
        packaged_db = Path(__file__).resolve().parent / "resources" / "gaddi.db"
        if target_path.resolve() == repo_data_db.resolve() and packaged_db.parent.exists():
            shutil.copyfile(str(target_path), str(packaged_db))
            packaged_synced = True

    return {
        "db_path": str(target_path),
        "schema_version": SCHEMA_VERSION,
        "canonical_digest": digest,
        "total_entries": total_entries,
        "accepted_entries": accepted_entries,
        "quarantined_entries": quarantined_entries,
        "total_senses": total_senses,
        "total_attestations": total_attestations,
        "total_varieties": len(varieties_data),
        "total_sources": len(sources_data),
        "packaged_copy_synced": packaged_synced,
    }


def check_database_sync(
    db_path: Optional[UnionPath] = None,
    data_dir: Optional[UnionPath] = None,
) -> Dict[str, Any]:
    """Verify database exists, passes foreign-key & FTS checks, and matches canonical JSON digest."""
    target_path = resolve_default_db_path(db_path)
    if not target_path.exists():
        raise DatabaseNotFoundError(
            f"SQLite database not found at '{target_path}'. Run 'gaddi db build' to generate it."
        )

    expected_digest = compute_canonical_digest(data_dir)
    conn = sqlite3.connect(str(target_path))
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
        fk_issues = conn.execute("PRAGMA foreign_key_check").fetchall()
        conn.execute("INSERT INTO entries_fts(entries_fts) VALUES('integrity-check')")
        stored_digest = meta.get("canonical_digest")
        is_synced = (stored_digest == expected_digest) and (len(fk_issues) == 0)
        return {
            "db_path": str(target_path),
            "is_synced": is_synced,
            "stored_digest": stored_digest,
            "expected_digest": expected_digest,
            "foreign_key_issues": len(fk_issues),
            "schema_version": meta.get("schema_version"),
            "total_entries": int(meta.get("total_entries", 0)),
            "accepted_entries": int(meta.get("accepted_entries", 0)),
            "quarantined_entries": int(meta.get("quarantined_entries", 0)),
        }
    finally:
        conn.close()


class GaddiDatabase:
    """Read-only SQLite + FTS5 query interface over the canonical Gaddi database."""

    def __init__(
        self,
        db_path: Optional[UnionPath] = None,
        data_dir: Optional[UnionPath] = None,
        check_sync: bool = True,
    ):
        self.db_path = resolve_default_db_path(db_path)
        self.data_dir = resolve_canonical_data_dir(data_dir)

        if not self.db_path.exists():
            raise DatabaseNotFoundError(
                f"SQLite database not found at '{self.db_path}'. Run 'gaddi db build' to generate it."
            )

        if check_sync:
            status = check_database_sync(self.db_path, self.data_dir)
            if status["foreign_key_issues"]:
                raise DatabaseOutOfSyncError(
                    f"SQLite database '{self.db_path}' failed foreign-key check ({status['foreign_key_issues']} violations)."
                )
            if not status["is_synced"]:
                raise DatabaseOutOfSyncError(
                    f"SQLite database '{self.db_path}' is out of sync with canonical JSON files "
                    f"(stored={status['stored_digest']}, expected={status['expected_digest']}). "
                    "Rebuild with 'gaddi db build'."
                )

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _hydrate_entries(self, conn: sqlite3.Connection, rows: List[sqlite3.Row]) -> List[LexicalEntry]:
        if not rows:
            return []
        entry_ids = [r["id"] for r in rows]
        placeholders = ",".join("?" for _ in entry_ids)

        sense_rows = conn.execute(
            f"SELECT * FROM senses WHERE entry_id IN ({placeholders}) ORDER BY entry_id, sense_index",
            entry_ids,
        ).fetchall()
        att_rows = conn.execute(
            f"SELECT * FROM attestations WHERE entry_id IN ({placeholders}) ORDER BY entry_id, id",
            entry_ids,
        ).fetchall()

        senses_by_id: Dict[str, List[Sense]] = {}
        for sr in sense_rows:
            tp_raw = sr["translation_provenance_json"]
            senses_by_id.setdefault(sr["entry_id"], []).append(
                Sense(
                    sense_index=sr["sense_index"],
                    definition_en=sr["definition_en"],
                    definition_hi=sr["definition_hi"],
                    definition_ur=sr["definition_ur"],
                    definition_as=sr["definition_as"],
                    definition_bn=sr["definition_bn"],
                    semantic_field=sr["semantic_field"],
                    examples=[],
                    translation_status=sr["translation_status"],
                    translation_provenance=json.loads(tp_raw) if tp_raw else None,
                )
            )

        atts_by_id: Dict[str, List[Attestation]] = {}
        for ar in att_rows:
            verified = None if ar["verified"] is None else bool(ar["verified"])
            atts_by_id.setdefault(ar["entry_id"], []).append(
                Attestation(
                    source_id=ar["source_id"],
                    page_or_section=ar["page_or_section"] or "",
                    source_spelling=ar["source_spelling"] or "",
                    context=ar["context"] or "",
                    transcription_raw=ar["transcription_raw"],
                    verified=verified,
                )
            )

        entries: List[LexicalEntry] = []
        for r in rows:
            entries.append(
                LexicalEntry(
                    id=r["id"],
                    lemma_devanagari=r["lemma_devanagari"],
                    variety_id=r["variety_id"],
                    senses=senses_by_id.get(r["id"], []),
                    attestations=atts_by_id.get(r["id"], []),
                    lemma_ipa=r["lemma_ipa"],
                    lemma_perso_arabic=r["lemma_perso_arabic"],
                    lemma_takri=r["lemma_takri"],
                    original_transcription=r["original_transcription"],
                    normalized_headword=r["normalized_headword"],
                    part_of_speech=r["part_of_speech"],
                    gender=r["gender"],
                    evidence_status=r["evidence_status"],
                    comparative_notes=r["comparative_notes"],
                    editorial_notes=r["editorial_notes"],
                    homonym_index=r["homonym_index"],
                    metadata=json.loads(r["metadata_json"] or "{}"),
                )
            )
        return entries

    def get_by_id(self, entry_id: str, include_unverified: bool = False) -> Optional[LexicalEntry]:
        """Fetch an entry by its unique stable ID (excluding quarantined records by default)."""
        with self._connect() as conn:
            sql = "SELECT * FROM entries WHERE id = ?"
            params: List[Any] = [entry_id]
            if not include_unverified:
                sql += " AND is_quarantined = 0"
            row = conn.execute(sql, params).fetchone()
            if row is None:
                return None
            return self._hydrate_entries(conn, [row])[0]

    def lookup_exact(
        self,
        lemma: str,
        dataset: Optional[str] = None,
        variety_id: Optional[str] = None,
        jk_only: bool = False,
        include_unverified: bool = False,
        limit: int = 100,
    ) -> List[LexicalEntry]:
        """Exact match lookup across Devanagari, Perso-Arabic, Roman transcription, normalized headword, and IPA."""
        q = (lemma or "").strip()
        if not q:
            return []
        q_lower = q.lower()
        clauses = [
            "(e.lemma_devanagari = ? OR LOWER(COALESCE(e.original_transcription, '')) = ? "
            "OR e.normalized_headword = ? OR LOWER(COALESCE(e.lemma_ipa, '')) = ? "
            "OR e.lemma_perso_arabic = ?)"
        ]
        params: List[Any] = [q, q_lower, q, q_lower, q]
        if not include_unverified:
            clauses.append("e.is_quarantined = 0")
        if dataset:
            clauses.append("e.dataset = ?")
            params.append(dataset)
        if variety_id:
            clauses.append("e.variety_id = ?")
            params.append(variety_id)
        if jk_only:
            clauses.append("v.is_jk_variety = 1")

        sql = (
            "SELECT e.* FROM entries e JOIN varieties v ON e.variety_id = v.id "
            f"WHERE {' AND '.join(clauses)} ORDER BY e.id ASC LIMIT ?"
        )
        params.append(int(limit))
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
            return self._hydrate_entries(conn, rows)

    def search_with_scores(
        self,
        query: str,
        *,
        dataset: Optional[str] = None,
        variety_id: Optional[str] = None,
        jk_only: bool = False,
        domain: Optional[str] = None,
        pos: Optional[str] = None,
        lang: Optional[str] = None,
        prefix: bool = False,
        include_unverified: bool = False,
        limit: int = 50,
    ) -> List[Dict[str, Any]]:
        """Execute ranked FTS5 full-text search returning entries paired with BM25 scores."""
        match_expr = build_fts_match_expression(query, prefix=prefix, lang=lang)
        if match_expr is None:
            return []

        weights = ", ".join(str(w) for w in FTS_COLUMN_WEIGHTS)
        clauses = ["entries_fts MATCH ?"]
        params: List[Any] = [match_expr]

        if not include_unverified:
            clauses.append("e.is_quarantined = 0")
        if dataset:
            clauses.append("e.dataset = ?")
            params.append(dataset)
        if variety_id:
            clauses.append("e.variety_id = ?")
            params.append(variety_id)
        if jk_only:
            clauses.append("v.is_jk_variety = 1")
        if domain:
            clauses.append("e.domain = ?")
            params.append(domain)
        if pos:
            clauses.append("e.part_of_speech = ?")
            params.append(pos)

        sql = (
            f"SELECT e.*, bm25(entries_fts, {weights}) AS rank_score "
            "FROM entries_fts "
            "JOIN entries e ON entries_fts.entry_id = e.id "
            "JOIN varieties v ON e.variety_id = v.id "
            f"WHERE {' AND '.join(clauses)} "
            "ORDER BY rank_score ASC, e.id ASC LIMIT ?"
        )
        params.append(int(limit))

        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
            entries = self._hydrate_entries(conn, rows)
            return [
                {"entry": entry, "bm25_score": float(row["rank_score"])}
                for entry, row in zip(entries, rows)
            ]

    def search(
        self,
        query: str,
        *,
        dataset: Optional[str] = None,
        variety_id: Optional[str] = None,
        jk_only: bool = False,
        domain: Optional[str] = None,
        pos: Optional[str] = None,
        lang: Optional[str] = None,
        prefix: bool = False,
        include_unverified: bool = False,
        limit: int = 50,
    ) -> List[LexicalEntry]:
        """Execute ranked FTS5 search and return matching LexicalEntry objects."""
        scored = self.search_with_scores(
            query,
            dataset=dataset,
            variety_id=variety_id,
            jk_only=jk_only,
            domain=domain,
            pos=pos,
            lang=lang,
            prefix=prefix,
            include_unverified=include_unverified,
            limit=limit,
        )
        return [item["entry"] for item in scored]

    def get_stats(self) -> Dict[str, Any]:
        """Return summary statistics directly from the SQLite database."""
        with self._connect() as conn:
            meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
            by_dataset = {
                r["dataset"]: r["cnt"]
                for r in conn.execute("SELECT dataset, COUNT(*) AS cnt FROM entries GROUP BY dataset ORDER BY cnt DESC")
            }
            by_variety_accepted = {
                r["variety_id"]: r["cnt"]
                for r in conn.execute(
                    "SELECT variety_id, COUNT(*) AS cnt FROM entries WHERE is_quarantined = 0 GROUP BY variety_id ORDER BY cnt DESC"
                )
            }
            by_status = {
                r["evidence_status"]: r["cnt"]
                for r in conn.execute(
                    "SELECT evidence_status, COUNT(*) AS cnt FROM entries GROUP BY evidence_status ORDER BY cnt DESC"
                )
            }
            return {
                "db_path": str(self.db_path),
                "schema_version": meta.get("schema_version"),
                "library_version": meta.get("library_version"),
                "canonical_digest": meta.get("canonical_digest"),
                "total_entries": int(meta.get("total_entries", 0)),
                "accepted_entries": int(meta.get("accepted_entries", 0)),
                "quarantined_entries": int(meta.get("quarantined_entries", 0)),
                "total_senses": int(meta.get("total_senses", 0)),
                "total_attestations": int(meta.get("total_attestations", 0)),
                "total_varieties": int(meta.get("total_varieties", 0)),
                "total_sources": int(meta.get("total_sources", 0)),
                "by_dataset": by_dataset,
                "by_variety_accepted": by_variety_accepted,
                "by_evidence_status": by_status,
            }


def get_database_stats(
    db_path: Optional[UnionPath] = None,
    data_dir: Optional[UnionPath] = None,
    check_sync: bool = True,
) -> Dict[str, Any]:
    """Return statistics from the canonical SQLite database."""
    return GaddiDatabase(db_path=db_path, data_dir=data_dir, check_sync=check_sync).get_stats()


def search_database(
    query: str,
    *,
    dataset: Optional[str] = None,
    variety_id: Optional[str] = None,
    jk_only: bool = False,
    domain: Optional[str] = None,
    pos: Optional[str] = None,
    lang: Optional[str] = None,
    prefix: bool = False,
    include_unverified: bool = False,
    limit: int = 50,
    db_path: Optional[UnionPath] = None,
    data_dir: Optional[UnionPath] = None,
) -> List[LexicalEntry]:
    """Convenience search over the synced Gaddi SQLite/FTS5 database."""
    db = GaddiDatabase(db_path=db_path, data_dir=data_dir, check_sync=True)
    return db.search(
        query,
        dataset=dataset,
        variety_id=variety_id,
        jk_only=jk_only,
        domain=domain,
        pos=pos,
        lang=lang,
        prefix=prefix,
        include_unverified=include_unverified,
        limit=limit,
    )
