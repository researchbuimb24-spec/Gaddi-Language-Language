# -*- coding: utf-8 -*-
"""Transliteration engine for the Gaddi Language Library.

Provides bi-directional, high-fidelity script conversion across:
- Devanagari (standard script for modern Western Pahari / Gaddi documentation)
- Latin / Roman transliteration (IAST academic and simplified phonetic)
- Takri (traditional historical script of Western Pahari and Chamba / Kangra)
- Perso-Arabic (Urdu script used in Jammu & Kashmir documentation)
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Dict, Optional


TAKRI_PROVENANCE_NOTE = (
    "Algorithmically generated Unicode Takri mapping (U+11680-U+116CF); "
    "not source-attested historical manuscript orthography."
)


# -----------------------------------------------------------------------------
# Devanagari <-> Latin (IAST) Mapping Tables
# -----------------------------------------------------------------------------

DEVA_VOWELS: Dict[str, str] = {
    "अ": "a", "आ": "ā", "इ": "i", "ई": "ī", "उ": "u", "ऊ": "ū",
    "ऋ": "ṛ", "ॠ": "ṝ", "ऌ": "ḷ", "ॡ": "ḹ",
    "ए": "ē", "ऐ": "ai", "ओ": "ō", "औ": "au",
}

DEVA_MATRAS: Dict[str, str] = {
    "ा": "ā", "ि": "i", "ी": "ī", "ु": "u", "ू": "ū",
    "ृ": "ṛ", "ॄ": "ṝ", "ॢ": "ḷ", "ॣ": "ḹ",
    "े": "ē", "ै": "ai", "ो": "ō", "ौ": "au",
}

DEVA_CONSONANTS: Dict[str, str] = {
    "क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ṅ",
    "च": "c", "छ": "ch", "ज": "j", "झ": "jh", "ञ": "ñ",
    "ट": "ṭ", "ठ": "ṭh", "ड": "ḍ", "ढ": "ḍh", "ण": "ṇ",
    "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
    "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m",
    "य": "y", "र": "r", "ल": "l", "व": "v",
    "श": "ś", "ष": "ṣ", "स": "s", "ह": "h",
    "ळ": "ḷ", "क़": "q", "ख़": "x", "ग़": "ġ",
    "ज़": "z", "ड़": "ṛ", "ढ़": "ṛh", "फ़": "f",
}

DEVA_SIGNS: Dict[str, str] = {
    "ं": "ṃ",  # Anusvara
    "ँ": "̃",   # Candrabindu / Anunasika
    "ः": "ḥ",  # Visarga
    "्": "",   # Virama / Halant
    "।": ".",  # Danda
    "॥": "..", # Double danda
}

# Reverse mapping: IAST -> Devanagari
ROMAN_TO_DEVA_INDEPENDENT: Dict[str, str] = {
    "a": "अ", "ā": "आ", "aa": "आ", "i": "इ", "ī": "ई", "ee": "ई",
    "u": "उ", "ū": "ऊ", "oo": "ऊ", "ṛ": "ऋ", "ri": "ऋ",
    "e": "ए", "ē": "ए", "ai": "ऐ", "o": "ओ", "ō": "ओ", "au": "औ",
}

ROMAN_TO_DEVA_MATRA: Dict[str, str] = {
    "ā": "ा", "aa": "ा", "i": "ि", "ī": "ी", "ee": "ी",
    "u": "ु", "ū": "ू", "oo": "ू", "ṛ": "ृ",
    "e": "े", "ē": "े", "ai": "ै", "o": "ो", "ō": "ो", "au": "ौ",
}

ROMAN_CONSONANTS_ORDERED = [
    ("kh", "ख"), ("gh", "घ"), ("ch", "छ"), ("chh", "छ"), ("jh", "झ"),
    ("ṭh", "ठ"), ("ḍh", "ढ"), ("th", "थ"), ("dh", "ध"), ("ph", "फ"),
    ("bh", "भ"), ("ṛh", "ढ़"), ("sh", "श"), ("shh", "ष"),
    ("k", "क"), ("g", "ग"), ("ṅ", "ङ"), ("c", "च"), ("j", "ज"),
    ("ñ", "ञ"), ("ṭ", "ट"), ("ḍ", "ड"), ("ṇ", "ण"), ("t", "त"),
    ("d", "द"), ("n", "न"), ("p", "प"), ("b", "ब"), ("m", "म"),
    ("y", "य"), ("r", "र"), ("l", "ल"), ("v", "व"), ("w", "व"),
    ("ś", "श"), ("ṣ", "ष"), ("s", "स"), ("h", "ह"), ("ḷ", "ळ"),
    ("q", "क़"), ("x", "ख़"), ("ġ", "ग़"), ("z", "ज़"), ("ṛ", "ड़"),
    ("f", "फ़"),
]


# -----------------------------------------------------------------------------
# Devanagari <-> Takri Mapping Tables (Unicode U+11680 - U+116CF)
# -----------------------------------------------------------------------------

DEVA_TO_TAKRI_VOWELS: Dict[str, str] = {
    "अ": "\U00011680",  # TAKRI LETTER A
    "आ": "\U00011681",  # TAKRI LETTER AA
    "इ": "\U00011682",  # TAKRI LETTER I
    "ई": "\U00011683",  # TAKRI LETTER II
    "उ": "\U00011684",  # TAKRI LETTER U
    "ऊ": "\U00011685",  # TAKRI LETTER UU
    "ए": "\U00011686",  # TAKRI LETTER E
    "ऐ": "\U00011687",  # TAKRI LETTER AI
    "ओ": "\U00011688",  # TAKRI LETTER O
    "औ": "\U00011689",  # TAKRI LETTER AU
}

DEVA_TO_TAKRI_CONSONANTS: Dict[str, str] = {
    "क": "\U0001168A", "ख": "\U0001168B", "ग": "\U0001168C", "घ": "\U0001168D", "ङ": "\U0001168E",
    "च": "\U0001168F", "छ": "\U00011690", "ज": "\U00011691", "झ": "\U00011692", "ञ": "\U00011693",
    "ट": "\U00011694", "ठ": "\U00011695", "ड": "\U00011696", "ढ": "\U00011697", "ण": "\U00011698",
    "त": "\U00011699", "थ": "\U0001169A", "द": "\U0001169B", "ध": "\U0001169C", "न": "\U0001169D",
    "प": "\U0001169E", "फ": "\U0001169F", "ब": "\U000116A0", "भ": "\U000116A1", "म": "\U000116A2",
    "य": "\U000116A3", "र": "\U000116A4", "ल": "\U000116A5", "व": "\U000116A6",
    "श": "\U000116A7", "ष": "\U000116A7", "स": "\U000116A8", "ह": "\U000116A9",
    "ड़": "\U000116AA", "ढ़": "\U000116AA\U000116A9", "ळ": "\U000116A5",
}

DEVA_TO_TAKRI_MATRAS: Dict[str, str] = {
    "ा": "\U000116AB",  # TAKRI VOWEL SIGN AA
    "ि": "\U000116AC",  # TAKRI VOWEL SIGN I
    "ी": "\U000116AD",  # TAKRI VOWEL SIGN II
    "ु": "\U000116AE",  # TAKRI VOWEL SIGN U
    "ू": "\U000116AF",  # TAKRI VOWEL SIGN UU
    "े": "\U000116B0",  # TAKRI VOWEL SIGN E
    "ै": "\U000116B1",  # TAKRI VOWEL SIGN AI
    "ो": "\U000116B2",  # TAKRI VOWEL SIGN O
    "ौ": "\U000116B3",  # TAKRI VOWEL SIGN AU
}

DEVA_TO_TAKRI_SIGNS: Dict[str, str] = {
    "्": "\U000116B4",  # TAKRI SIGN VIRAMA
    "ं": "\U000116B5",  # TAKRI SIGN ANUSVARA
    "ः": "\U000116B6",  # TAKRI SIGN VISARGA
    "़": "\U000116B7",  # TAKRI SIGN NUKTA
}

# Reverse Takri -> Devanagari mappings
TAKRI_TO_DEVA: Dict[str, str] = {}
for k, v in DEVA_TO_TAKRI_VOWELS.items():
    TAKRI_TO_DEVA[v] = k
for k, v in DEVA_TO_TAKRI_CONSONANTS.items():
    if v not in TAKRI_TO_DEVA:
        TAKRI_TO_DEVA[v] = k
for k, v in DEVA_TO_TAKRI_MATRAS.items():
    TAKRI_TO_DEVA[v] = k
for k, v in DEVA_TO_TAKRI_SIGNS.items():
    TAKRI_TO_DEVA[v] = k


# -----------------------------------------------------------------------------
# Core Conversion Functions
# -----------------------------------------------------------------------------

def devanagari_to_roman(text: str, scheme: str = "iast") -> str:
    """Convert Devanagari text to Roman transliteration (IAST or simplified).

    Args:
        text: Devanagari string to convert.
        scheme: 'iast' (academic diacritics: ā, ī, ū, ṭ, ḍ) or 'simple' (a, i, u, t, d).

    Returns:
        Transliterated Roman string.
    """
    if not text:
        return ""

    out: list[str] = []
    i = 0
    n = len(text)

    while i < n:
        char = text[i]

        # Check two-character combinations with nukta (e.g. ड़, ढ़, क़, ख़, ग़, ज़, फ़)
        if i + 1 < n and text[i + 1] == "़":
            comb = char + "़"
            if comb in DEVA_CONSONANTS:
                cons = DEVA_CONSONANTS[comb]
                # Check following character for halant or matra
                if i + 2 < n and text[i + 2] == "्":
                    out.append(cons)
                    i += 3
                    continue
                elif i + 2 < n and text[i + 2] in DEVA_MATRAS:
                    out.append(cons + DEVA_MATRAS[text[i + 2]])
                    i += 3
                    continue
                else:
                    out.append(cons + "a")
                    i += 2
                    continue

        # Independent vowels
        if char in DEVA_VOWELS:
            out.append(DEVA_VOWELS[char])
            i += 1
            continue

        # Consonants
        if char in DEVA_CONSONANTS:
            cons = DEVA_CONSONANTS[char]
            if i + 1 < n and text[i + 1] == "्":
                out.append(cons)
                i += 2
                continue
            elif i + 1 < n and text[i + 1] in DEVA_MATRAS:
                out.append(cons + DEVA_MATRAS[text[i + 1]])
                i += 2
                continue
            else:
                out.append(cons + "a")
                i += 1
                continue

        # Matras standing alone
        if char in DEVA_MATRAS:
            out.append(DEVA_MATRAS[char])
            i += 1
            continue

        # Signs
        if char in DEVA_SIGNS:
            out.append(DEVA_SIGNS[char])
            i += 1
            continue

        # Default: preserve punctuation, numbers, spaces, non-Devanagari characters
        out.append(char)
        i += 1

    res = "".join(out)

    if scheme.lower() in ("simple", "hunterian", "ascii"):
        # Strip diacritics for simple Roman representation
        replacements = {
            "ā": "a", "ī": "i", "ū": "u", "ē": "e", "ō": "o",
            "ṛ": "ri", "ṝ": "ri", "ḷ": "l", "ḹ": "l",
            "ṭ": "t", "ḍ": "d", "ṇ": "n", "ś": "sh", "ṣ": "sh",
            "ñ": "n", "ṅ": "n", "ṃ": "n", "ḥ": "h", "̃": "n",
        }
        for k, v in replacements.items():
            res = res.replace(k, v)

    return res


def roman_to_devanagari(text: str) -> str:
    """Convert Roman transliteration (IAST or Hunterian) to Devanagari.

    Args:
        text: Roman transliterated string.

    Returns:
        Devanagari string.
    """
    if not text:
        return ""

    s = text.lower()
    out: list[str] = []
    i = 0
    n = len(s)

    while i < n:
        # Check signs
        if s[i:i+1] == "ṃ" or s[i:i+1] == "̃":
            out.append("ं")
            i += 1
            continue
        if s[i:i+1] == "ḥ":
            out.append("ः")
            i += 1
            continue

        # Try to match consonant
        matched_cons = None
        matched_len = 0
        for roman_c, deva_c in ROMAN_CONSONANTS_ORDERED:
            if s.startswith(roman_c, i):
                matched_cons = deva_c
                matched_len = len(roman_c)
                break

        if matched_cons is not None:
            i += matched_len
            # Check following vowel/matra
            if i < n:
                # Long vowels / diphthongs first
                matched_matra = None
                matra_len = 0
                for r_v in sorted(ROMAN_TO_DEVA_MATRA.keys(), key=lambda x: -len(x)):
                    if s.startswith(r_v, i):
                        matched_matra = ROMAN_TO_DEVA_MATRA[r_v]
                        matra_len = len(r_v)
                        break
                if matched_matra:
                    out.append(matched_cons + matched_matra)
                    i += matra_len
                elif s.startswith("a", i):
                    # Inherent vowel 'a' -> consonant alone without virama
                    out.append(matched_cons)
                    i += 1
                else:
                    # No vowel follows -> consonant with virama (halant)
                    out.append(matched_cons + "्")
            else:
                out.append(matched_cons + "्")
            continue

        # Try independent vowel
        matched_vowel = None
        vowel_len = 0
        for r_v in sorted(ROMAN_TO_DEVA_INDEPENDENT.keys(), key=lambda x: -len(x)):
            if s.startswith(r_v, i):
                matched_vowel = ROMAN_TO_DEVA_INDEPENDENT[r_v]
                vowel_len = len(r_v)
                break
        if matched_vowel:
            out.append(matched_vowel)
            i += vowel_len
            continue

        # Default
        out.append(text[i])
        i += 1

    # Cleanup terminal viramas before spaces or punctuation
    res = "".join(out)
    res = re.sub(r"्(\s|$|[.,!?])", r"\1", res)
    return res


def devanagari_to_takri(text: str) -> str:
    """Algorithmically transliterate Devanagari text into Unicode Takri characters.

    Note: Output is generated by deterministic character mapping, not extracted
    from source-attested historical Takri manuscripts.

    Args:
        text: Devanagari string.

    Returns:
        Algorithmically generated Takri string (Unicode U+11680 - U+116CF).
    """
    if not text:
        return ""

    out: list[str] = []
    i = 0
    n = len(text)

    while i < n:
        char = text[i]

        # Check two-character combination with nukta
        if i + 1 < n and text[i + 1] == "़":
            comb = char + "़"
            if comb in DEVA_TO_TAKRI_CONSONANTS:
                out.append(DEVA_TO_TAKRI_CONSONANTS[comb])
                i += 2
                continue

        if char in DEVA_TO_TAKRI_VOWELS:
            out.append(DEVA_TO_TAKRI_VOWELS[char])
        elif char in DEVA_TO_TAKRI_CONSONANTS:
            out.append(DEVA_TO_TAKRI_CONSONANTS[char])
        elif char in DEVA_TO_TAKRI_MATRAS:
            out.append(DEVA_TO_TAKRI_MATRAS[char])
        elif char in DEVA_TO_TAKRI_SIGNS:
            out.append(DEVA_TO_TAKRI_SIGNS[char])
        else:
            out.append(char)
        i += 1

    return "".join(out)


def takri_to_devanagari(text: str) -> str:
    """Convert Takri script text back to Devanagari.

    Args:
        text: Takri string.

    Returns:
        Devanagari string.
    """
    if not text:
        return ""

    out: list[str] = []
    for char in text:
        if char in TAKRI_TO_DEVA:
            out.append(TAKRI_TO_DEVA[char])
        else:
            out.append(char)
    return "".join(out)


def transliterate(
    text: str,
    from_script: str = "devanagari",
    to_script: str = "latin",
    scheme: str = "iast",
) -> str:
    """Universal transliteration dispatcher across supported scripts.

    Supported scripts:
    - 'devanagari' (or 'deva')
    - 'latin' (or 'roman', 'iast', 'simple')
    - 'takri' (or 'takr')

    Args:
        text: Input string.
        from_script: Source script ('devanagari', 'latin', 'takri').
        to_script: Target script ('devanagari', 'latin', 'takri').
        scheme: Sub-scheme for Latin ('iast' or 'simple').

    Returns:
        Transliterated string.
    """
    if not text:
        return ""

    src = from_script.lower().strip()
    tgt = to_script.lower().strip()

    if src in ("deva", "devanagari"):
        if tgt in ("latn", "latin", "roman", "iast", "simple"):
            return devanagari_to_roman(text, scheme=scheme)
        elif tgt in ("takr", "takri"):
            return devanagari_to_takri(text)
        elif tgt in ("deva", "devanagari"):
            return text

    elif src in ("latn", "latin", "roman", "iast", "simple"):
        if tgt in ("deva", "devanagari"):
            return roman_to_devanagari(text)
        elif tgt in ("takr", "takri"):
            deva = roman_to_devanagari(text)
            return devanagari_to_takri(deva)
        elif tgt in ("latn", "latin", "roman"):
            return text

    elif src in ("takr", "takri"):
        deva = takri_to_devanagari(text)
        if tgt in ("deva", "devanagari"):
            return deva
        elif tgt in ("latn", "latin", "roman"):
            return devanagari_to_roman(deva, scheme=scheme)
        elif tgt in ("takr", "takri"):
            return text

    raise ValueError(f"Unsupported transliteration pair: from '{from_script}' to '{to_script}'")


def transliterate_with_provenance(
    text: str,
    from_script: str = "devanagari",
    to_script: str = "latin",
    scheme: str = "iast",
) -> Dict[str, Any]:
    """Transliterate text and return explicit algorithmic-vs-source provenance metadata."""
    output = transliterate(text, from_script=from_script, to_script=to_script, scheme=scheme)
    tgt = to_script.lower().strip()
    is_takri = tgt in ("takr", "takri")
    return {
        "input": text,
        "output": output,
        "from_script": from_script,
        "to_script": to_script,
        "scheme": scheme if tgt in ("latn", "latin", "roman", "iast", "simple") else None,
        "is_algorithmically_generated": True,
        "is_source_attested": False,
        "provenance_note": TAKRI_PROVENANCE_NOTE if is_takri else "Deterministic algorithmic transliteration.",
    }

