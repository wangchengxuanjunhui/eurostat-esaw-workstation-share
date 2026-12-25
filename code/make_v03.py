# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.3.md from v0.2 with assertion-checked P2 revisions.

Round-011 candidate 1: light revision addressing the four new P2 items in
对抗自审_v02.md (Gate B re-review, major judge deepseek-v4-pro; second vendor glm-4-flash).
Writes make_v03_check.json (replacement log).
"""
import json, os

S3 = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(S3, "Manuscript_draft_v0.2.md")
out_path = os.path.join(S3, "Manuscript_draft_v0.3.md")
t = open(src_path, encoding="utf-8").read()
log = []

def rep(old, new, tag):
    global t
    c = t.count(old)
    if c != 1:
        raise AssertionError(f"[{tag}] expected 1 occurrence, found {c}: {old[:90]}")
    t = t.replace(old, new)
    log.append(tag)

# ---- Header + footer version stamp ----
rep("> **DRAFT v0.2 — Journal of Safety Research (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-011 candidate 1 (revision of v0.1 against Gate B review 对抗自审_v01.md). Author-date citations, 7 tables (Table 6 reduced; full subgroup table in Supplementary Table S3), 5 figure legends, 3 Journal of Safety Research self-citations. Descriptive ecological analysis; no causal claims.",
    "> **DRAFT v0.3 — Journal of Safety Research (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-011 candidate 1 (light revision of v0.2 addressing the four P2 items of Gate B re-review 对抗自审_v02.md). Author-date citations, 7 tables (Table 6 reduced; full subgroup table in Supplementary Table S3), 5 figure legends, 3 Journal of Safety Research self-citations. Descriptive ecological analysis; no causal claims.",
    "header_v03")

rep("*Internal working draft v0.2. Numbers traceable to `阶段2-Eurostat工位类型/results_stage2.json`, `wrkstat_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v02.py and 门禁核验_v0.2.md.*",
    "*Internal working draft v0.3. Numbers traceable to `阶段2-Eurostat工位类型/results_stage2.json`, `wrkstat_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v03.py and 门禁核验_v0.3.md.*",
    "footer_v03")

# ---- P2-3: align wording with Table 1 column "Not reporting or all NSP" ----
rep("Country-years in which all categories were recorded as no information numbered 11 in 2014 (CH, DE, FI, IE, IS, IT, LT, MT, PT, SE, UK) and 7 in 2024 (CH, FI, IE, LT, MT, PT, SE);",
    "Country-years that were not reporting or had all workstation categories recorded as no information (the Not reporting or all NSP column of Table 1) numbered 11 in 2014 (CH, DE, FI, IE, IS, IT, LT, MT, PT, SE, UK) and 7 in 2024 (CH, FI, IE, LT, MT, PT, SE);",
    "P2-3_Table1_wording")

# ---- P2-2: make the denominator of the small-count FAT Wilson intervals explicit in results ----
rep("their fatal OCC_MOB_JRNY shares were CY 80.00% (4 of 5; Wilson 95% interval 37.55–96.38), EE 43.75% (7 of 16; 23.10–66.82) and LU 30.00% (3 of 10; 10.78–60.32). Wilson 95% intervals for all main-sample countries in both years are reported in Supplementary Tables S1 and S2.",
    "the proportions of reported fatal accidents at occasional or mobile workstations were CY 80.00% (4 of 5; Wilson 95% interval 37.55–96.38), EE 43.75% (7 of 16; 23.10–66.82) and LU 30.00% (3 of 10; 10.78–60.32), all expressed on the reported fatal total denominator rather than the three-classified-category denominator used for the main shares. Wilson 95% intervals on the reported fatal total denominator for all main-sample countries in both years are reported in Supplementary Tables S1 and S2.",
    "P2-2_s31_reported_total_denominator")

rep("Among the five 2024 FAT main-sample countries with fewer than 20 fatal accidents, the country-level OCC_MOB_JRNY shares were CY 20.00% (1 of 5; Wilson 95% interval 3.62–62.45), EE 50.00% (7 of 14; 26.80–73.20), IS 20.00% (1 of 5; 3.62–62.45), LU 75.00% (3 of 4; 30.06–95.44) and SI 30.77% (4 of 13; 12.68–57.63).",
    "Among the five 2024 FAT main-sample countries with fewer than 20 fatal accidents, the proportions of reported fatal accidents at occasional or mobile workstations (reported fatal total denominator) were CY 20.00% (1 of 5; Wilson 95% interval 3.62–62.45), EE 50.00% (7 of 14; 26.80–73.20), IS 20.00% (1 of 5; 3.62–62.45), LU 75.00% (3 of 4; 30.06–95.44) and SI 30.77% (4 of 13; 12.68–57.63).",
    "P2-2_s33_reported_total_denominator")

# ---- P2-1: sector J (41.22%) not in reduced Table 6 - point to Supplementary Table S3 ----
rep("transportation and storage (H, 44.78%, n = 21), information and communication (J, 41.22%, n = 21) and electricity and gas (D, 36.39%, n = 20).",
    "transportation and storage (H, 44.78%, n = 21), information and communication (J, 41.22%, n = 21) and electricity and gas (D, 36.39%, n = 20). Sector J has 8 main-sample countries for FAT, below the Table 6 criterion of at least 10 countries in both severity categories, so it appears in Supplementary Table S3 rather than in Table 6.",
    "P2-1_sectorJ_S3_pointer")

# ---- P2-4: note on the denominator rank-correlation correction (Table 2 note) ----
rep("OTH = other workstation.",
    "OTH = other workstation. The country-level Spearman rank correlations are computed across countries between the classified-denominator and reported-total denominator shares; an earlier working-draft value derived from category medians was not submitted or published and is superseded by the country-level values reported here.",
    "P2-4_rank_correction_note")

open(out_path, "w", encoding="utf-8", newline="\n").write(t)
json.dump({"source": "Manuscript_draft_v0.2.md", "output": "Manuscript_draft_v0.3.md",
           "replacements": len(log), "log": log, "status": "ok"},
          open(os.path.join(S3, "make_v03_check.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("OK", len(log), "replacements")
for x in log:
    print(" -", x)
