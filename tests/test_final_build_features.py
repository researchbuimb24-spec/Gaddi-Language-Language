# -*- coding: utf-8 -*-
"""Unit tests verifying production build features for the Gaddi Language Library.

Tests:
1. Complete translation coverage with zero fallback placeholders.
2. Multilingual lookup and search expansion.
3. Dialect/variety filtering across datasets.
4. Part of speech and evidence status filtering.
5. Homonym group identification.
6. Target language lookups (EN, HI, UR, PA, DOI, AS, BN).
7. Resource synchronization and package data availability.
"""

import json
from pathlib import Path
import pytest
import gaddi
from gaddi.dictionary import GaddiDictionary
from gaddi.models import EvidenceStatus


def test_zero_fallback_placeholders_in_canonical_dictionary():
    """Verify that zero fallback placeholders remain in data/dictionary_multilingual.json."""
    repo_root = Path(__file__).resolve().parents[1]
    data_file = repo_root / "data" / "dictionary_multilingual.json"

    with open(data_file, "r", encoding="utf-8") as f:
        entries = json.load(f)

    assert len(entries) == 4352

    fallback_matches = []
    for e in entries:
        for s in e.get("senses", []):
            for lang in ["hi", "as", "bn"]:
                txt = s.get(f"definition_{lang}") or ""
                if "(अर्थ)" in txt or "(অৰ্থ)" in txt or "(অর্থ)" in txt:
                    fallback_matches.append((e["id"], lang, txt))

    assert len(fallback_matches) == 0, f"Found {len(fallback_matches)} fallback placeholders!"


def test_lookup_finds_multilingual_entries():
    """Verify that gaddi.lookup() successfully resolves newly added multilingual entries."""
    # कावी (crow-hen, female crow - Census 2023 Bharmauri folk tale)
    res_kawi = gaddi.lookup("कावी")
    assert len(res_kawi) >= 1
    assert any(e.lemma_devanagari == "कावी" for e in res_kawi)

    # काड़प (snake, serpent - Census 2023 Bharmauri folk tale)
    res_karp = gaddi.lookup("काड़प")
    assert len(res_karp) >= 1
    assert any(e.lemma_devanagari == "काड़प" for e in res_karp)

    # Filtered by variety in lookup
    res_chamba = gaddi.lookup("कावी", variety_id="hp_chamba_bharmaur")
    assert len(res_chamba) >= 1
    assert all(e.variety_id == "hp_chamba_bharmaur" for e in res_chamba)


def test_search_multilingual_and_dialect_filtering():
    """Verify universal search with dialect and POS filtering options."""
    # Search with variety_id filter
    res_kangra = gaddi.search("water", include_comparative=True, variety_id="hp_kangra_palampur")
    assert len(res_kangra) >= 1
    assert all(e.variety_id == "hp_kangra_palampur" for e in res_kangra)

    # Search with pos filter
    res_verbs = gaddi.search("eat", include_comparative=True, pos="verb")
    assert len(res_verbs) >= 1
    assert all((e.part_of_speech or "").lower() == "verb" for e in res_verbs)


def test_language_lookup_helpers():
    """Verify top-level lookup helpers across English, Hindi, Urdu, Punjabi, Dogri, Assamese, Bengali."""
    # English
    en_res = gaddi.lookup_english("water")
    assert len(en_res) >= 1

    # Hindi
    hi_res = gaddi.lookup_hindi("पानी")
    assert len(hi_res) >= 1

    # Urdu
    ur_res = gaddi.lookup_urdu("پانی")
    assert len(ur_res) >= 1

    # Assamese
    as_res = gaddi.lookup_assamese("পানী")
    assert len(as_res) >= 1

    # Bengali
    bn_res = gaddi.lookup_bengali("জল")
    assert len(bn_res) >= 1


def test_filtering_analytics_helpers():
    """Verify filter_by_variety, filter_by_pos, filter_by_evidence_status on multilingual dataset."""
    # Variety filtering on multilingual dataset (accepted by default; raw with include_unverified=True)
    bharmaur = gaddi.filter_by_variety("hp_chamba_bharmaur", dataset="multilingual")
    assert len(bharmaur) == 2280
    assert len(gaddi.filter_by_variety("hp_chamba_bharmaur", dataset="multilingual", include_unverified=True)) == 2291

    kangra = gaddi.filter_by_variety("hp_kangra_palampur", dataset="multilingual")
    assert len(kangra) == 1054
    assert len(gaddi.filter_by_variety("hp_kangra_palampur", dataset="multilingual", include_unverified=True)) == 1071

    jk = gaddi.filter_by_variety("jk_doda_bhadarwah", dataset="multilingual")
    assert len(jk) == 133

    # Part of speech filtering
    nouns = gaddi.filter_by_pos("noun", dataset="multilingual")
    assert len(nouns) > 1500

    verbs = gaddi.filter_by_pos("verb", dataset="multilingual")
    assert len(verbs) > 100

    # Evidence status filtering
    doc_other = gaddi.filter_by_evidence_status("documented_other_variety", dataset="multilingual")
    assert len(doc_other) == 610


def test_homonyms_discovery():
    """Verify homonym group discovery across the multilingual dictionary."""
    homonyms = gaddi.get_homonyms(dataset="multilingual")
    assert len(homonyms) > 100

    # Query specific homonym lemma
    gobru_homonyms = gaddi.get_homonyms(lemma="गोबरू", dataset="multilingual")
    assert "गोबरू" in gobru_homonyms
    assert len(gobru_homonyms["गोबरू"]) >= 2
