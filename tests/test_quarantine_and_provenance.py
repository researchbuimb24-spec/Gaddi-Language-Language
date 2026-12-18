"""Regression tests for unverified quarantine, opt-in research access, and provenance integrity."""

import json
from pathlib import Path
import pytest

import gaddi
from gaddi.cli import (
    build_parser,
    cmd_compare,
    cmd_dictionary,
    cmd_export,
    cmd_search,
    cmd_translate,
)
from gaddi.dictionary import GaddiDictionary, UNVERIFIED_EVIDENCE_STATUSES
from gaddi.models import Attestation, EvidenceStatus, LexicalEntry, Sense
from gaddi.registry import default_sources


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_ethnobotanical_needs_review_quarantined_across_public_apis():
    """Ensure needs_review ethnobotanical records (e.g. gaddi-dict-2433) never leak into default public APIs."""
    # Headword and ID lookups
    assert gaddi.lookup("जंगली पालक") == []
    assert gaddi.lookup("लाहौल तरोड़ू") == []
    assert gaddi.get_multilingual_by_id("gaddi-dict-2433") is None

    # Language-specific lookups
    assert gaddi.lookup_assamese("বন পালেং") == []
    assert gaddi.lookup_bengali("বুনো পালং") == []

    # Translations (both legacy from_lang and modern source/target signatures)
    assert gaddi.translate("Palak", from_lang="en") == []
    assert gaddi.translate("Palak", source="en", target="gaddi") == []
    assert gaddi.translate("বন পালেং", from_lang="as") == []
    assert gaddi.translate("জंगली पालक", source="gaddi", target="en") == []

    # Search endpoints
    assert gaddi.search("Palak", include_multilingual=False) == []
    assert gaddi.search("Palak", include_multilingual=True) == []
    assert gaddi.search_multilingual("Palak") == []
    assert gaddi.search_multilingual("जंगली पालक") == []

    # Filtering & analytics endpoints
    assert gaddi.filter_by_evidence_status("needs_review", dataset="multilingual") == []
    assert not any(
        e.evidence_status in UNVERIFIED_EVIDENCE_STATUSES
        for e in gaddi.get_multilingual_entries()
    )
    assert not any(
        e.evidence_status in UNVERIFIED_EVIDENCE_STATUSES
        for e in gaddi.filter_by_variety("hp_kangra_palampur", dataset="multilingual")
    )
    assert not any(
        e.evidence_status in UNVERIFIED_EVIDENCE_STATUSES
        for e in gaddi.filter_by_pos("noun", dataset="multilingual")
    )

    # Homonyms must exclude quarantined pairs like फकुड़ा (2459/2473) and आखें (2464/2476)
    homonyms = gaddi.get_homonyms(dataset="multilingual")
    assert "फकुड़ा" not in homonyms
    assert "आखें" not in homonyms

    # Variety comparison must not surface needs_review entries by default
    comp = gaddi.compare_varieties("जंगली पालक")
    assert comp["total_matches"] == 0


def test_explicit_include_unverified_opt_in_and_audit_accessor():
    """Verify research access works when include_unverified=True and get_unverified_entries() lists all quarantined records."""
    unverified = gaddi.get_unverified_entries()
    assert len(unverified) == 778
    assert all(e.evidence_status == EvidenceStatus.NEEDS_REVIEW.value for e in unverified)

    # Opt-in lookups & search
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.lookup("जंगली पालक", include_unverified=True))
    assert gaddi.get_multilingual_by_id("gaddi-dict-2433", include_unverified=True) is not None
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.lookup_assamese("বন পালেং", include_unverified=True))
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.lookup_bengali("বুনো পালং", include_unverified=True))
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.translate("Palak", source="en", target="gaddi", include_unverified=True))
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.search("Palak", include_multilingual=True, include_unverified=True))
    assert any(e.id == "gaddi-dict-2433" for e in gaddi.search_multilingual("Palak", include_unverified=True))
    assert len(gaddi.filter_by_evidence_status("needs_review", dataset="multilingual", include_unverified=True)) == 768
    assert gaddi.compare_varieties("जंगली पालक", include_unverified=True)["total_matches"] == 1
    assert "फकुड़ा" in gaddi.get_homonyms(dataset="multilingual", include_unverified=True)


@pytest.mark.parametrize(
    "status",
    [
        EvidenceStatus.NEEDS_REVIEW.value,
        EvidenceStatus.DISPUTED.value,
        EvidenceStatus.UNVERIFIED_LEAD.value,
        EvidenceStatus.COMMUNITY_SUBMITTED_UNVERIFIED.value,
    ],
)
def test_all_four_unverified_statuses_quarantined_across_methods(status: str):
    """Ensure all four quarantined statuses are excluded across all GaddiDictionary lookup/filter paths."""
    entry = LexicalEntry(
        id=f"unver-{status}",
        lemma_devanagari="परीक्षा",
        lemma_ipa="parīkṣā",
        variety_id="hp_chamba_bharmaur",
        part_of_speech="noun",
        evidence_status=status,
        senses=[
            Sense(
                sense_index=1,
                definition_en="quarantineprobe",
                definition_hi="परीक्षणशब्दावली",
                definition_ur="ٹیسٹلفظ",
                definition_as="পৰীক্ষাশব্দ",
                definition_bn="পরীক্ষাশব্দ",
            )
        ],
        attestations=[Attestation(source_id="radha_2020", page_or_section="Table 1")],
        metadata={"categories": ["testcat"], "translations": {"pa": "ਪਰੀਖਿਆ", "doi": "परीक्षा"}},
    )
    d = GaddiDictionary(entries=[entry], auto_load_defaults=False)

    assert d.get_by_id(entry.id) is None
    assert d.lookup("परीक्षा") == []
    assert d.lookup_english("quarantineprobe") == []
    assert d.lookup_hindi("परीक्षणशब्दावली") == []
    assert d.lookup_urdu("ٹیسٹلفظ") == []
    assert d.lookup_assamese("পৰীক্ষাশব্দ") == []
    assert d.lookup_bengali("পরীক্ষাশব্দ") == []
    assert d.lookup_punjabi("ਪਰੀਖਿਆ") == []
    assert d.lookup_dogri("परीक्षा") == []
    assert d.translate("quarantineprobe", source="en", target="gaddi") == []
    assert d.search("quarantineprobe") == []
    assert d.search_by_category("testcat") == []
    assert d.get_synonyms("quarantineprobe") == []
    assert d.get_variants("परीक्षा") == []
    assert d.filter_by_variety("hp_chamba_bharmaur") == []
    assert d.filter_by_pos("noun") == []
    assert d.filter_by_evidence_status(status) == []
    assert d.compare_varieties("परीक्षा")["total_matches"] == 0
    assert len(d.get_unverified_entries()) == 1

    # Opt-in reveals the quarantined entry
    assert d.get_by_id(entry.id, include_unverified=True) == entry
    assert d.lookup("परीक्षा", include_unverified=True) == [entry]
    assert d.lookup_english("quarantineprobe", include_unverified=True) == [entry]
    assert d.translate("quarantineprobe", source="en", target="gaddi", include_unverified=True) == [entry]
    assert d.search("quarantineprobe", include_unverified=True) == [entry]
    assert d.filter_by_evidence_status(status, include_unverified=True) == [entry]


def test_cli_quarantine_and_include_unverified_flag(tmp_path, capsys):
    """Verify CLI subcommands exclude quarantined entries by default and allow --include-unverified."""
    parser = build_parser()
    for subcmd in [
        ["dictionary", "--search", "Palak", "--include-unverified"],
        ["search", "Palak", "--include-unverified"],
        ["translate", "Palak", "--to", "gaddi", "--include-unverified"],
        ["compare", "जंगली पालक", "--include-unverified"],
        ["export", "--include-unverified"],
    ]:
        args = parser.parse_args(subcmd)
        assert args.include_unverified is True

    # Default CLI dictionary blocks ID and search for needs_review
    ret_id_blocked = cmd_dictionary(entry_id="gaddi-dict-2433")
    assert ret_id_blocked == 1
    err = capsys.readouterr().err
    assert "quarantined" in err.lower()

    ret_dict_default = cmd_dictionary(search_query="Palak")
    assert ret_dict_default == 0
    assert "0 entries matched" in capsys.readouterr().out

    ret_dict_opt = cmd_dictionary(search_query="Palak", include_unverified=True)
    assert ret_dict_opt == 0
    assert "जंगली पालक" in capsys.readouterr().out

    # Default CLI translate (--to gaddi) blocks needs_review
    ret_tr_default = cmd_translate("Palak", "en", True, True, None, to_lang="gaddi")
    assert ret_tr_default == 0
    assert "No verified" in capsys.readouterr().out

    ret_tr_opt = cmd_translate("Palak", "en", True, True, None, to_lang="gaddi", include_unverified=True)
    assert ret_tr_opt == 0
    assert "जंगली पालक" in capsys.readouterr().out

    # CLI compare respects quarantine
    cmd_compare("जंगली पालक")
    assert "Total Matches Found: 0" in capsys.readouterr().out
    cmd_compare("जंगली पालक", include_unverified=True)
    assert "Total Matches Found: 1" in capsys.readouterr().out

    # CLI export excludes unverified by default
    d_with_unver = tmp_path / "export_def.json"
    cmd_export(str(d_with_unver), "json", jk_only=False)
    exported = json.loads(d_with_unver.read_text(encoding="utf-8"))
    assert not any(x["evidence_status"] in UNVERIFIED_EVIDENCE_STATUSES for x in exported)


def test_grierson_provenance_translation_status_and_1928_separation():
    """Verify Grierson entries never claim AS/BN source attestation, separate 1916 vs 1928, and set verified=False."""
    assert default_sources.get("grierson_1928") is not None

    with open(REPO_ROOT / "data" / "dictionary_multilingual.json", encoding="utf-8") as f:
        dm = json.load(f)
    with open(REPO_ROOT / "data" / "dictionary_unified.json", encoding="utf-8") as f:
        du = json.load(f)

    for e in dm:
        src_ids = {a["source_id"] for a in e.get("attestations", [])}
        if "grierson_1916" in src_ids or "grierson_1928" in src_ids:
            for s in e.get("senses", []):
                assert s.get("translation_status") != "source_attested", (
                    f"{e['id']} still claims source_attested despite editorial AS/BN glosses"
                )
        for a in e.get("attestations", []):
            pos = a.get("page_or_section") or ""
            if pos.startswith("grierson-lsi1928"):
                assert a["source_id"] == "grierson_1928", f"{e['id']} conflates 1928 citation under {a['source_id']}"
            if a["source_id"] in ("grierson_1916", "grierson_1928", "bailey_1908", "radha_2020"):
                assert a.get("verified") is False, f"{e['id']} attestation {a['source_id']} should be verified=False"

    for e in du:
        for a in e.get("attestations", []):
            pos = a.get("page_or_section") or ""
            if pos.startswith("grierson-lsi1928"):
                assert a["source_id"] == "grierson_1928", f"Unified {e['id']} conflates 1928 citation"

    # The 6 Kangra entries misattributed to grierson_1916 now cite kumari_2026
    for eid in ("gaddi-dict-3654", "gaddi-dict-3655", "gaddi-dict-3656", "gaddi-dict-3657", "gaddi-dict-3658", "gaddi-dict-3669"):
        entry = next(e for e in dm if e["id"] == eid)
        assert entry["variety_id"] == "hp_kangra_palampur"
        assert entry["attestations"][0]["source_id"] == "kumari_2026"


def test_ethnobotanical_reconciliation_and_no_column_shift_in_ipa():
    """Verify Radha ethnobotanical reconciliation (49 candidates -> 19 + 26 + 4 omitted/collapsed) and clean lemma_ipa."""
    with open(REPO_ROOT / "data" / "ethnobotanical_candidates_review.json", encoding="utf-8") as f:
        candidates = json.load(f)
    with open(REPO_ROOT / "data" / "dictionary_multilingual.json", encoding="utf-8") as f:
        dm = json.load(f)

    assert len(candidates) == 49
    radha_entries = [e for e in dm if any(a["source_id"] == "radha_2020" for a in e.get("attestations", []))]
    assert len(radha_entries) == 45
    assert sum(1 for e in radha_entries if e["evidence_status"] == "documented_other_variety") == 19
    assert sum(1 for e in radha_entries if e["evidence_status"] == "needs_review") == 26

    month_tokens = ("March–", "April–", "May–", "June–", "July–", "August–")
    for e in radha_entries:
        ipa = e.get("lemma_ipa") or ""
        assert not any(m in ipa for m in month_tokens), f"Column-shifted month string in {e['id']}.lemma_ipa: {ipa}"
        if e["evidence_status"] == "needs_review":
            assert all(a.get("verified") is False for a in e["attestations"])


def test_takri_provenance_distinction():
    """Verify datasets contain zero fabricated Takri forms and transliteration explicitly flags algorithmic output."""
    for fname in ("dictionary_multilingual.json", "dictionary_unified.json", "lexicon_jk.json", "lexicon_comparative.json"):
        with open(REPO_ROOT / "data" / fname, encoding="utf-8") as f:
            rows = json.load(f)
        assert all(not r.get("lemma_takri") for r in rows), f"Unexpected lemma_takri found in {fname}"

    meta = gaddi.transliterate_with_provenance("गद्दी", from_script="devanagari", to_script="takri")
    assert meta["is_algorithmically_generated"] is True
    assert meta["is_source_attested"] is False
    assert "not source-attested" in meta["provenance_note"].lower()


def test_census_2011_vs_2023_source_separation():
    """Phase 1: Ensure no lexical entry attributes census2023himachal pages to demographic census_2011."""
    for fname in ("dictionary_multilingual.json", "dictionary_unified.json"):
        rows = json.loads((REPO_ROOT / "data" / fname).read_text(encoding="utf-8"))
        for row in rows:
            for att in row.get("attestations", []):
                pos = att.get("page_or_section") or ""
                if "census2023himachal" in pos:
                    assert att["source_id"] == "census_2023_lsi", (
                        f"{fname} {row['id']} cites census2023himachal under {att['source_id']}"
                    )
                    assert att.get("verified") is True
                assert att["source_id"] != "census_2011", f"{fname} {row['id']} still cites census_2011"

    assert default_sources.get("census_2011") is not None
    assert default_sources.get("census_2023_lsi") is not None


def test_plsi_vol12_erroneous_citations_flagged():
    """Phase 2: Ensure PLSI Vol. 12 (2014) citations (which omit Gaddi) are flagged needs_review across datasets."""
    for fname in ("dictionary_multilingual.json", "vocabulary.json"):
        rows = json.loads((REPO_ROOT / "data" / fname).read_text(encoding="utf-8"))
        for row in rows:
            if any(a.get("source_id") == "plsi_vol12_2014" for a in row.get("attestations", [])):
                assert row["evidence_status"] == EvidenceStatus.NEEDS_REVIEW.value
                assert all(a.get("verified") is False for a in row["attestations"] if a["source_id"] == "plsi_vol12_2014")

    for cname in ("festivals.json", "deities.json", "proverbs.json", "culture.json", "songs.json", "stories.json"):
        rows = json.loads((REPO_ROOT / "data" / cname).read_text(encoding="utf-8"))
        for row in rows:
            if row.get("source_id") == "plsi_vol12_2014":
                assert row.get("evidence_status") == EvidenceStatus.NEEDS_REVIEW.value
            else:
                assert "PLSI Vol. 12" not in (row.get("source_citation") or "")


def test_bibliographic_consistency_radha_zoller_and_intake():
    """Phase 3: Verify corrected radha_2020 (PMC7054805) and zoller_2023 metadata and honest local intake claims."""
    radha = json.loads((REPO_ROOT / "data" / "sources.json").read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in radha}
    assert by_id["radha_2020"]["authors"] == ["Arti Thakur", "Somvir Singh", "Sunil Puri"]
    assert by_id["radha_2020"]["doi"] == "10.1155/2020/6280153"
    assert by_id["radha_2020"]["pmcid"] == "PMC7054805"
    assert by_id["zoller_2023"]["title"] == "Indo-Aryan and the Linguistic History and Prehistory of North India"
    assert "978-3-447-12014-2" in by_id["zoller_2023"]["isbn"]

    bib_doc = (REPO_ROOT / "docs" / "sources_and_bibliography.md").read_text(encoding="utf-8")
    assert "grierson_lsi_vol9_pt4.txt" not in bib_doc
    assert "bailey_1908_northern_himalayas.txt" not in bib_doc
    assert "No `A_Grammar_of_Gaddi.pdf` file is present" in bib_doc
    assert "10.1155/2020/6280153" in bib_doc


def test_dialect_classification_kangri_exp5_jk_and_kumari():
    """Phase 4: General Kangri is not hp_kangra_palampur; Exp 5/Chandar/Chakraborty/Kumari Sec 1.1 corrected."""
    dm = json.loads((REPO_ROOT / "data" / "dictionary_multilingual.json").read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in dm}

    # No general Kangri LSI Ch.2/Ch.6 record classified as hp_kangra_palampur
    for e in dm:
        if any(a.get("source_id") == "census_2023_lsi" for a in e.get("attestations", [])) and not any(
            a.get("source_id") == "kumari_2026" for a in e.get("attestations", [])
        ):
            assert e["variety_id"] != "hp_kangra_palampur" or "Bharmauri" in (e["attestations"][0].get("context") or "")

    assert by_id["gaddi-dict-2872"]["variety_id"] == "comparative_unlocated"
    assert by_id["gaddi-dict-2872"]["evidence_status"] == EvidenceStatus.NEEDS_REVIEW.value
    assert by_id["gaddi-dict-3626"]["variety_id"] == "jk_general"
    assert by_id["gaddi-dict-3626"]["evidence_status"] == EvidenceStatus.JK_CULTURAL_TERM.value
    assert by_id["gaddi-dict-3630"]["variety_id"] == "jk_doda_bhadarwah"
    assert by_id["gaddi-dict-3891"]["variety_id"] == "jk_doda_bhadarwah"
    assert by_id["gaddi-dict-3892"]["variety_id"] == "jk_general"
    assert by_id["gaddi-dict-3880"]["variety_id"] == "comparative_unlocated"


def test_field_level_translation_provenance_and_ipa_cleanliness():
    """Phase 5 & Phase 7: Every multilingual sense tracks field-level provenance and lemma_ipa has no raw Roman/IAST prose."""
    dm = json.loads((REPO_ROOT / "data" / "dictionary_multilingual.json").read_text(encoding="utf-8"))
    for e in dm:
        ipa = e.get("lemma_ipa")
        if ipa is not None:
            assert not any(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZāīūēōṛḷṇśṣṭḍṅñḥṁṝĕŏ:" for c in ipa), (
                f"Non-IPA string leaked in {e['id']}.lemma_ipa: {ipa}"
            )
            assert ipa != "near"
        for s in e["senses"]:
            tp = s.get("translation_provenance")
            assert isinstance(tp, dict)
            assert "original_headword" in tp and "definition_en" in tp
            for field in ("definition_hi", "definition_as", "definition_bn"):
                if s.get(field):
                    assert tp.get(field) == "editorial_translation_equivalent"


def test_resource_synchronization_clean():
    """Phase 8: Verify data/ and src/gaddi/resources/ are 100% synchronized."""
    from gaddi.validator import GaddiValidator

    report = GaddiValidator().validate_resource_synchronization()
    assert report.is_valid, f"Resource sync errors: {report.errors}"
