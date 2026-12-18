# Gaddi Language Library — Source Acquisition Report

**Workspace:** `C:\Users\Hp\Downloads\Gaddi-Language-Language-main`  
**Audit Date:** 2026-12-18  
**Policy:** Only legal, authoritative public-domain, open-access, or publisher/library channels are documented below. No files were downloaded or fabricated in `data/source_intake/`.

---

## 1. Summary of Missing Primary Sources (11 Target Works)

| Source ID | Author(s) & Year | Copyright / License Status | Authoritative Digital / Physical Location | Acquisition Feasibility | Target Staging Filename (`data/source_intake/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `grierson_1916` | Sir G. A. Grierson (1916) | **Public Domain** | Internet Archive (DLI / PAHAR scans of *LSI Vol. IX, Pt. IV: Specimens of the Pahari Languages and Gujuri*); University of Chicago DSAL LSI Portal (`https://dsal.uchicago.edu/books/lsi/`) | **Immediate (Free PD Download)** | `SRC_grierson_1916_lsi_vol9_pt4.pdf` |
| `grierson_1928` | Sir G. A. Grierson (1928) | **Public Domain** | Internet Archive (DLI / ASI scans of *LSI Vol. I, Pt. II: Comparative Vocabulary*); University of Chicago DSAL LSI Portal (`https://dsal.uchicago.edu/books/lsi/`) | **Immediate (Free PD Download)** | `SRC_grierson_1928_lsi_vol1_pt2.pdf` |
| `bailey_1908` | Rev. T. Grahame Bailey (1908) | **Public Domain** | Internet Archive (Univ. of California scan of *The Languages of the Northern Himalayas*, Royal Asiatic Society Monograph XII) | **Immediate (Free PD Download)** | `SRC_bailey_1908_northern_himalayas.pdf` |
| `radha_2020` | Arti Thakur, Somvir Singh, Sunil Puri *(cited in repo as Radha et al.)* (2020) | **Open Access (CC BY 4.0)** | PubMed Central `PMC7054805` / *The Scientific World Journal* (DOI: `10.1155/2020/6280153`, PMID: `32148467`) | **Immediate (Free OA PDF/XML)** | `SRC_radha_2020_pmc7054805.pdf` |
| `kumari_2026` | Preeti Kumari et al. (2026) | **Open Access (CC BY-NC 4.0)** *(3rd-party exclusions apply)* | UCL Press (`https://uclpress.co.uk/book/a-grammar-of-gaddi/`, DOI: `10.14324/111.9781800089938`), OAPEN (`10220782`), DOAB | **Immediate (Free OA PDF)** | `SRC_kumari_2026_grammar_of_gaddi.pdf` |
| `mehta_2019` | Shreya Mehta (2019) | **Open Access (CC BY 4.0)** | Smart Moves Journal *IJELLH* Vol. 7, Issue 7 (`https://ijellh.com/index.php/OJS/article/view/9304`), also indexed on CORE | **Immediate (Free OA PDF)** | `SRC_mehta_2019_ijellh_tam.pdf` |
| `chandar_2024` | Subhash Chandar (2024) | **Open Access (Academic Citation)** | *IJFMR* Vol. 6, Issue 1 (DOI: `10.36948/ijfmr.2024.v06i01.12781`, `ijfmr.com`) | **Immediate (Free OA PDF)** | `SRC_chandar_2024_ijfmr_saraj.pdf` |
| `chakraborty_2024` | Arka Chakraborty (2024) | **Educational Web Publication** *(Copyrighted)* | Jammu & Kashmir Arts Foundation (`https://jkartsfoundation.in/`) | **Online Inspection / Print-to-PDF for Private Research** | `SRC_chakraborty_2024_jkarts.pdf` *(private research only)* |
| `zoller_2023` | Claus Peter Zoller (2023) | **Copyrighted Monograph** | Harrassowitz Verlag (*Neuindische Studien*, Vol. 20: *Indo-Aryan and the Linguistic History and Prehistory of North India*) | **Purchase / Academic Library ILL** | `SRC_zoller_2023_harrassowitz.pdf` *(local research only; do not redistribute)* |
| `shashi_1977` | Dr. S. S. Shashi (1977) | **Copyrighted Print Book** | Sterling Publishers, New Delhi (199 pp.; catalogued at HathiTrust / national & university libraries) | **Physical Library Consultation / Purchase** | `SRC_shashi_1977_gaddi_chamba_extracts` *(private consultation only)* |
| `plsi_vol12_2014` *(+ Vol. 11)* | G. N. Devy, O. N. Koul (2014 / 2015 / 2017) | **Copyrighted Monograph** | Orient Blackswan (`orientblackswan.com`): Vol. 12 J&K (2014, ISBN `978-81-250-5517-4`, omits Gaddi); Vol. 11 HP Pt. 1 Hindi (2015, ISBN `978-8125056904`) & Pt. 2 English (2017, ISBN `978-9386296863`) | **Publisher Purchase / Library Consultation** | `SRC_plsi_vol11_hp` *(private consultation only)* |

---

## 2. Detailed Acquisition Notes by Source

### Tier A — Immediately Acquirable (Public Domain or Open Access)
1. **Grierson (1916), LSI Vol. IX, Pt. IV** & **Grierson (1928), LSI Vol. I, Pt. II:** Out of copyright; full scans are hosted on Internet Archive and DSAL. Acquiring both resolves 687 lexical attestations (`406` + `281` in `dictionary_multilingual.json`, plus `23` + `195` in `dictionary_unified.json`) and allows verification of `pp. 791–818`, `pp. 840–949`, and `grierson-lsi1928` forms.
2. **Bailey (1908), *The Languages of the Northern Himalayas*:** Out of copyright; full scan hosted on Internet Archive. Acquiring it verifies `123` `bailey_1908` entries and disambiguates Chamba vs. Kangra/Dharmsala pages (`pp. 42–55`).
3. **Thakur / Radha et al. (2020), `PMC7054805`:** CC BY 4.0 full text/XML on PubMed Central (`10.1155/2020/6280153`). Acquiring the official PMC XML/PDF resolves the author-name/journal discrepancy, verifies all 49 plant rows (`Tables 1–3`), resolves the 4 missing/collapsed candidates, and distinguishes *Ficus palmata* duplicates.
4. **Kumari et al. (2026), *A Grammar of Gaddi*:** CC BY-NC 4.0 PDF at UCL Press / OAPEN / DOAB (`10.14324/111.9781800089938`). Required to verify `1,086` `dm` entries (especially the `14` tagged `hp_chamba_bharmaur`) and confirm alignment with `data/gaddi_*.json`.
5. **Mehta (2019), IJELLH Vol. 7(7):** CC BY 4.0 PDF at IJELLH (`article/view/9304`). Required to verify `24` `dm` entries and `127` `verb_paradigms.json` records.
6. **Chandar (2024), IJFMR Vol. 6(1):** Open-access PDF (`10.36948/ijfmr.2024.v06i01.12781`). Required to verify J&K Saraj/Doda cultural terms and fix `hp_chamba_bharmaur` misattribution.
7. **Chakraborty (2024), J&K Arts Foundation:** Online article (`jkartsfoundation.in`). Inspect online for private verification of `cultural_terms_jk.json` and the 4 `dm` entries mislabeled `hp_chamba_bharmaur`.

### Tier B — Copyrighted Print / Institutional Acquisitions (Do Not Redistribute)
8. **Zoller (2023):** Published by Harrassowitz Verlag (*Neuindische Studien*, Vol. 20). Acquire via university library ILL or purchase; update `data/sources.json` title/metadata once inspected.
9. **Shashi (1977):** Sterling Publishers, New Delhi. Consult physical library copy; record exact verified pages before upgrading any `shashi_1977` entry or proverb.
10. **PLSI Vol. 11 (HP, 2015/2017) & Vol. 12 (J&K, 2014):** Purchase from Orient Blackswan or inspect in library. Confirm exact PLSI Vol. 11 pages for `नरसिंगा`, `ढोल`, and oral-heritage citations currently pointing to `plsi_vol12_2014`.
11. **Additional J&K Institutional Targets (already tracked in `docs/source_acquisition_tracker.csv`):** `dar_2022_thesis` (University of Kashmir, 142 pp.), `dar_ahmad_2024` (offprint request), `kaul_2006` (Eastern Book Linkers / Jammu / Sahitya Akademi / National Library / LoC), `singh_kumar_2000` (Dehradun monograph).

---

## 3. Operational Readiness: What Can Safely Be Expanded Now vs. What Must Wait

| Domain / Dictionary Section | Local Primary Source Available? | Safe to Expand Now? | Conditions / Blocker |
| :--- | :--- | :---: | :--- |
| **Bharmauri / Chamba HP (`hp_chamba_bharmaur`) from Census 2023** | **Yes** (`LSI_HIMACHAL_PRADESH.pdf`, Ch. 2 pp. 58–119 & Ch. 6 Bharmauri column) | **Yes (Safely Expandable)** | Keep `evidence_status="documented_other_variety"` / `"comparative_only"`; mark AS/BN editorial glosses `translation_equivalent` (not `source_attested`). |
| **J&K Gaddi (`jk_doda_bhadarwah`) from Dar & Sheikh 2022** | **Yes** (`dar_sheikh_2022.pdf`, pp. 245–258) | **Verification / Completion Only** | Most kinship, seasonal, calendar, and numeral tables (125–131 entries) are already extracted; only remaining unextracted prose/table tokens in `dar_sheikh_2022.pdf` can be verified/added without new fieldwork (`dar_2022_thesis` / `dar_ahmad_2024` required for real expansion). |
| **Kangri/Palampur (`hp_kangra_palampur`) from Kumari 2026** | **Partial** (`data/gaddi_*.json` extracts exist; PDF not staged) | **Hold Until OA PDF Staged** | Download OA UCL Press PDF into `data/source_intake/` first; `735` general Kangri LSI Ch. 2/6 entries are now isolated in `comparative_unlocated` (`needs_review`). |
| **Grierson 1916 / 1928 & Bailey 1908** | **No** (not in `data/source_intake/`) | **Blocked** | Download public-domain Internet Archive / DSAL copies first; do not add new Grierson/Bailey entries until local primary scans are staged and inspected. |
| **Ethnobotany (`radha_2020`, `singh_kumar_2000`)** | **No** (JSON candidate list only) | **Blocked** | Stage `PMC7054805` (Thakur, Singh & Puri 2020) OA PDF/XML and resolve species/district mapping before promoting any of the 26 `needs_review` entries or adding the 4 unrepresented candidates (`sl_no 11, 16, 20, 27`). |
| **Oral Heritage / Cultural (`shashi_1977`, `plsi_vol11`, `nirmohi_duggar`, `jkaacl_archive`)** | **No** | **Blocked** | Require physical/archival consultation; all primary `plsi_vol12_2014` records are flagged `needs_review`. |
