# -*- coding: utf-8 -*-
"""Anchor verification for STROBE_checklist_v0.3.md against Manuscript_draft_v0.3.md."""
import io
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.3.md")
ST = os.path.join(BASE, "STROBE_checklist_v0.3.md")
ST02 = os.path.join(BASE, "STROBE_checklist_v0.2.md")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


ms_text = io.open(MS, encoding="utf-8").read()
ms = ms_text.splitlines()
check(len(ms) == 394, f"manuscript line count {len(ms)} != 394")
check(len(ms_text) == 70446, f"manuscript char count {len(ms_text)} != 70446")
check(len(ms_text.encode("utf-8")) == 71009, f"manuscript byte count {len(ms_text.encode('utf-8'))} != 71009")

# section anchors
anchors = {
    1: "DRAFT v0.3",
    3: "# Workstation type composition",
    13: "## Abstract",
    15: "Information on the type of workstation",
    21: "## 1. Introduction",
    35: "## 2. Methods",
    73: "## 3. Results",
    117: "## 4. Discussion",
    143: "## Declarations",
    165: "## References",
    190: "## Tables",
    370: "## Figure legends",
    384: "## Supplementary material",
    394: "Internal working draft v0.3",
}
for n, key in anchors.items():
    check(key in ms[n - 1], f"anchor missing at L{n}: {key}")

# table headings
tables = {
    192: "### Table 1.",
    230: "### Table 2.",
    267: "### Table 3.",
    280: "### Table 4.",
    293: "### Table 5.",
    311: "### Table 6.",
    347: "### Table 7.",
}
for n, key in tables.items():
    check(ms[n - 1].startswith(key), f"table heading missing at L{n}: {key}")

# figure legends
for n, k in {372: "**Figure 1.**", 374: "**Figure 2.**", 376: "**Figure 3.**",
             378: "**Figure 4.**", 380: "**Figure 5.**"}.items():
    check(ms[n - 1].startswith(k), f"figure legend missing at L{n}: {k}")

# references: 20 entries between L167 and L186
refs = [ln for ln in ms[166:186] if ln.startswith("- ")]
check(len(refs) == 20, f"reference count {len(refs)} != 20")
check("von Elm" in refs[-1], "STROBE reference (von Elm) not last reference")
jsr = [r for r in refs if "Journal of Safety Research" in r]
check(len(jsr) == 3, f"JSR self-citations {len(jsr)} != 3")

# abstract and keywords
m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Key words", ms_text, re.S)
check(m is not None, "abstract block not found")
if m:
    aw = len(m.group(1).split())
    check(aw == 242, f"abstract words {aw} != 242")
check(len(re.findall(r"Key words", ms_text)) == 1, "keywords block issue")

# placeholders
check(ms_text.count("[To be completed") == 1, "To be completed placeholder count != 1")
check(ms_text.count("[To be confirmed") == 7, "To be confirmed placeholder count != 7")

# key facts at cited lines
facts = {
    77: ["341 potential country-years", "239 D_GE4 country-years in 23 countries",
         "222 D_GE4 country-years in 22 countries", "Not reporting or all NSP column of Table 1",
         "not reporting or had all workstation categories recorded as no information"],
    79: ["99.85%", "0.15%", "19.08%", "18.84%"],
    81: ["48.0 fatal accidents", "4 to 830", "0 of 263", "reported fatal total denominator",
         "37.55", "10.78", "CY 80.00%"],
    85: ["23.56%", "58.33%", "36.00", "62.16"],
    89: ["0.9947", "0.9982", "0.9977", "0.9792", "22.43%", "45.45%"],
    93: ["28.77", "19.45", "36.12", "17.00", "17.81"],
    95: ["reported fatal total denominator", "3.62", "12.68", "CY 20.00%"],
    99: ["6.45", "0.68", "7.78"],
    103: ["22.10%", "50.96%"],
    107: ["55.49%", "75.00%", "30.08%", "11.15%", "Sector J has 8 main-sample countries for FAT",
          "Supplementary Table S3 rather than in Table 6"],
    111: ["27.91", "17.07", "28.77", "31.24", "16.18", "29.20"],
    113: ["21.50", "23.86%", "28.34", "17.81", "6.35", "21.22%", "23.26%", "31.18", "26.94",
          "25.45", "29.08", "16.79", "18.24"],
    25: ["wrkstat", "USU_IN", "OCC_MOB_JRNY", "OTH", "NSP"],
    65: ["Python 3.14.7", "NumPy 2.5.3", "pandas 3.1.1", "SciPy 1.18.1"],
    135: ["ecological analysis", "not registered in a public registry"],
    149: ["Code availability", "Supplementary Tables S1"],
    161: ["STROBE"],
    265: ["an earlier working-draft value derived from category medians was not submitted or published",
          "superseded by the country-level values reported here"],
}
for n, keys in facts.items():
    for k in keys:
        check(k in ms[n - 1], f"fact missing at L{n}: {k}")

# ---- STROBE v0.3 file checks ----
st_text = io.open(ST, encoding="utf-8").read()
st_lines = st_text.splitlines()
rows = [ln for ln in st_lines if re.match(r"^\| \d+[a-e]? \|", ln)]
check(len(rows) == 34, f"STROBE rows {len(rows)} != 34")
ids = [re.match(r"^\| (\d+[a-e]?) \|", r).group(1) for r in rows]
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18",
                "19", "20", "21", "22"]
check(ids == expected_ids, "STROBE item ids mismatch")
statuses = [r.split("|")[4].strip() for r in rows]
check(statuses.count("Reported") == 32, f"Reported count {statuses.count('Reported')} != 32")
check(statuses.count("Pending") == 1, f"Pending count {statuses.count('Pending')} != 1")
check(statuses.count("N/A") == 1, f"N/A count {statuses.count('N/A')} != 1")
check(statuses[ids.index("6b")] == "N/A", "item 6b not N/A")
check(statuses[ids.index("22")] == "Pending", "item 22 not Pending")
check("| Reported | 32 |" in st_text and "| Pending | 1 |" in st_text
      and "| N/A | 1 |" in st_text, "summary table mismatch")
check("Manuscript_draft_v0.3.md" in st_text, "manuscript name missing")
check("manuscript v0.3" in st_lines[0], "title version missing")
check("v0.2" not in st_lines[2], "header still references v0.2")
check("70,446" in st_text and "71,009" in st_text, "v0.3 size facts missing")
check("## v0.3 修订在本清单的对应更新" in st_text, "v0.3 update section missing")
for token in ["P2-1", "P2-2", "P2-3", "P2-4", "verify_strobe_v03.py"]:
    check(token in st_text, f"v0.3 token missing: {token}")
check("Sector J has 8 main-sample countries" not in st_text, "unexpected English quote in STROBE")
# rows updated for v0.3
row_map = {}
for r in rows:
    row_map[re.match(r"^\| (\d+[a-e]?) \|", r).group(1)] = r
for rid, token in {
    "6a": "v0.3 P2-3", "12b": "v0.3 P2-1", "12c": "v0.3 P2-2",
    "13b": "v0.3 P2-3", "14a": "v0.3 P2-2", "14b": "v0.3 P2-2",
    "16a": "v0.3 P2-2", "16b": "v0.3 P2-4", "16c": "v0.3 P2-2",
    "17": "v0.3 P2-1",
}.items():
    check(token in row_map[rid], f"row {rid} missing {token}")
# v0.2 checklist preserved
check(os.path.exists(ST02), "v0.2 STROBE file missing")
st02_text = io.open(ST02, encoding="utf-8").read()
check("manuscript v0.2" in st02_text and "Manuscript_draft_v0.2.md" in st02_text,
      "v0.2 STROBE appears modified")

print(f"checks={checks} failures={len(fails)}")
for f in fails:
    print("FAIL:", f.encode("ascii", "replace").decode())
sys.exit(1 if fails else 0)
