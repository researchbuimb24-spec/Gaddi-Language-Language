# -*- coding: utf-8 -*-
"""Unit tests for the Gaddi transliteration engine."""

import pytest
import gaddi
from gaddi.transliteration import (
    devanagari_to_roman,
    devanagari_to_takri,
    roman_to_devanagari,
    takri_to_devanagari,
    transliterate,
)


def test_devanagari_to_roman_iast():
    """Verify Devanagari to IAST Roman transliteration."""
    assert devanagari_to_roman("नवाला") == "navālā"
    assert devanagari_to_roman("कावी") == "kāvī"
    assert devanagari_to_roman("पाणी") == "pāṇī"
    assert devanagari_to_roman("घोड़ा") == "ghōṛā"
    assert devanagari_to_roman("चोला") == "cōlā"
    assert devanagari_to_roman("हड़वारी") == "haṛavārī"


def test_devanagari_to_roman_simple():
    """Verify simplified ASCII/Hunterian Roman transliteration."""
    res = devanagari_to_roman("कावी", scheme="simple")
    assert res == "kavi"
    res_pani = devanagari_to_roman("पाणी", scheme="simple")
    assert res_pani == "pani"


def test_roman_to_devanagari():
    """Verify Roman transliteration back to Devanagari."""
    assert roman_to_devanagari("kāvī") == "कावी"
    assert roman_to_devanagari("navālā") == "नवाला"
    assert roman_to_devanagari("ghoṛā") == "घोड़ा"


def test_takri_bidirectional():
    """Verify Takri script conversion and round-trip fidelity."""
    # Convert Devanagari to Takri
    takri_nawala = devanagari_to_takri("नवाला")
    takri_pani = devanagari_to_takri("पाणी")
    takri_kawi = devanagari_to_takri("कावी")

    assert len(takri_nawala) > 0
    assert len(takri_pani) > 0
    assert len(takri_kawi) > 0

    # Round trip: Takri -> Devanagari
    assert takri_to_devanagari(takri_nawala) == "नवाला"
    assert takri_to_devanagari(takri_pani) == "पाणी"
    assert takri_to_devanagari(takri_kawi) == "कावी"


def test_universal_transliterate_api():
    """Verify top-level gaddi.transliterate() API endpoint."""
    # Deva to Roman
    assert gaddi.transliterate("गद्दी", from_script="devanagari", to_script="latin") == "gaddī"
    # Deva to Takri
    takri_text = gaddi.transliterate("गद्दी", from_script="devanagari", to_script="takri")
    assert takri_text == "\U0001168C\U0001169B\U000116B4\U0001169B\U000116AD"
    # Takri to Deva
    assert gaddi.transliterate(takri_text, from_script="takri", to_script="devanagari") == "गद्दी"
    # Roman to Deva
    assert gaddi.transliterate("kawi", from_script="latin", to_script="devanagari") == "कवि"


def test_transliterate_empty_and_edge_cases():
    """Verify graceful handling of empty strings, punctuation, and digits."""
    assert gaddi.transliterate("", "devanagari", "latin") == ""
    assert gaddi.transliterate("123, 456!", "devanagari", "latin") == "123, 456!"
    assert gaddi.devanagari_to_roman("") == ""
    assert gaddi.roman_to_devanagari("") == ""
    assert gaddi.devanagari_to_takri("") == ""
    assert gaddi.takri_to_devanagari("") == ""
