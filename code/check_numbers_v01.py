# -*- coding: utf-8 -*-
"""Numeric and citation assertions for Manuscript_draft_v0.1.md (round-011 candidate 1)."""
import json, os, re, sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat工位类型")
S3 = os.path.join(BASE, "阶段3-Eurostat工位类型")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
text = open(os.path.join(S3, "Manuscript_draft_v0.1.md"), encoding="utf-8").read()
norm = text.replace("\u2212", "-").replace("\u2013", "-")
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def pct(x, nd=2):
    return f"{x * 100:.{nd}f}"


def has(s):
    return s in norm


def has_num(x, nd=2, signed=False):
    s = pct(x, nd)
    if signed:
        s = ("+" if x > 0 else "") + s
    return has(s)


# 1. Draft header, abstract length
check("DRAFT v0.1" in text, "missing DRAFT v0.1 header")
check("Journal of Safety Research" in text, "missing target journal")
m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Key words", text, re.S)
check(m is not None, "abstract block not found")
abstract = m.group(1) if m else ""
aw = len(abstract.split())
check(150 <= aw <= 250, f"abstract word count {aw} outside 150-250")
check(len(re.findall(r"Key words", text)) == 1, "keywords block issue")

# 2. Core numbers from stage 2 JSON present in the manuscript
t2 = res["table2_composition"]
for year, sev in [("2024", "D_GE4"), ("2024", "FAT"), ("2014", "D_GE4"), ("2014", "FAT")]:
    c = t2[year][sev]["src"]["categories"]["OCC_MOB_JRNY"]
    check(has(pct(c["median"])), f"{year} {sev} OCC median {pct(c['median'])} missing")
    check(has(pct(c["q1"])), f"{year} {sev} OCC q1 missing")
    check(has(pct(c["q3"])), f"{year} {sev} OCC q3 missing")
    check(abs(c["n"] - t2[year][sev]["src"]["n_country_years"]) < 0.01, "n mismatch")
    check(has(f"{c['boot_ci'][0]*100:.2f}-{c['boot_ci'][1]*100:.2f}") or
          has(f"{c['boot_ci'][0]*100:.2f} to {c['boot_ci'][1]*100:.2f}"),
          f"{year} {sev} OCC boot CI missing")
    u = t2[year][sev]["src"]["categories"]["USU_IN"]
    check(has(pct(u["median"])), f"{year} {sev} USU_IN median {pct(u['median'])} missing")

# pooled composition
for sev in ["D_GE4", "FAT"]:
    c = t2["pooled_main_2014_2024"][sev]["src"]["categories"]["OCC_MOB_JRNY"]
    check(has(pct(c["median"])), f"pooled {sev} OCC median missing")
    check(c["n"] in (222, 217), "pooled n unexpected")
    check(has(pct(c["q1"])) and has(pct(c["q3"])), f"pooled {sev} IQR missing")

# paired differences 2024 (P1) and 2014 (S1)
p24 = res["table3_paired_diff"]["2024"]["by_cat"]["OCC_MOB_JRNY"]
check(p24["n"] == 22 and p24["n_pos"] == 19 and p24["n_neg"] == 3, "P1 counts")
check(has("+28.77"), "P1 median +28.77 missing")
check(has("19.45") and has("36.12"), "P1 CI missing")
check(has("15.81") and has("37.57"), "P1 IQR missing")
p14 = res["table3_paired_diff"]["2014"]["by_cat"]["OCC_MOB_JRNY"]
check(p14["n"] == 18 and p14["n_pos"] == 17 and p14["n_neg"] == 1, "S1 counts")
check(has("+17.00"), "S1 median +17.00 missing")
check(has("13.98") and has("29.63"), "S1 CI missing")
u24 = res["table3_paired_diff"]["2024"]["by_cat"]["USU_IN"]
check(has("-31.10"), "2024 USU_IN paired diff missing")
check(u24["n_pos"] == 2 and u24["n_neg"] == 20, "USU_IN sign counts")
u14 = res["table3_paired_diff"]["2014"]["by_cat"]["USU_IN"]
check(has("-19.30"), "2014 USU_IN paired diff missing")
check(u14["n_pos"] == 0 and u14["n_neg"] == 18, "2014 USU_IN sign counts")

# paired change 2014-2024 (P2, P3)
c_f = res["table4_paired_change"]["FAT"]["by_cat"]["OCC_MOB_JRNY"]
c_d = res["table4_paired_change"]["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]
check(c_f["n"] == 19 and c_f["n_pos"] == 12 and c_f["n_neg"] == 7, "P2 counts")
check(has("+6.45"), "P2 median +6.45 missing")
check(has("-5.85") and has("24.45"), "P2 CI missing")
check(c_d["n"] == 19 and c_d["n_pos"] == 9 and c_d["n_neg"] == 10, "P3 counts")
check(has("-0.68"), "P3 median -0.68 missing")
check(has("-1.36") and has("2.99"), "P3 CI missing")

# sample counts in Table 1
cby = res["table1_sample_flow"]["counts_by_year"]
for yr, key in [("2014", "valid_ge4"), ("2014", "main_ge4"), ("2014", "main_fat"),
                ("2024", "valid_ge4"), ("2024", "main_ge4"), ("2024", "main_fat"),
                ("2020", "flag_b_pair"), ("2014", "main_pair"), ("2024", "main_pair"),
                ("2024", "main_fat_ge20"), ("2014", "main_fat_ge20")]:
    v = cby[yr][key]
    check(v is not None, f"missing count {yr} {key}")

# sensitivity values
check(has("27.91"), "TOTAL-denominator paired diff missing")
check(has("31.24"), "FAT>=20 paired diff missing")
check(has("16.18"), "2014 FAT>=20 paired diff missing")
check(has("21.50"), "pooled country-mean diff missing")
check(has("12.34") and has("29.62"), "pooled country-mean CI missing")
check(has("21.17") and has("38.05"), "weighted diff CI missing")
check(has("31.18"), "weighted mean diff missing")
check(has("17.81"), "PL-excluded 2014 diff missing")
check(has("28.34"), "excluding DE/IT/IS diff missing")
check(has("7.78"), "FAT>=20 change missing")
check(has("29.20") and has("23.86") and has("54.17") and has("58.85"), "threshold sensitivity numbers")

# 3. References: 20 entries, 3 JSR self-citations, all cited
refs_block = text.split("## References", 1)[1].split("---", 1)[0]
refs = [ln for ln in refs_block.splitlines() if ln.strip().startswith("- ")]
check(len(refs) == 20, f"reference count {len(refs)} != 20")
jsr = [r for r in refs if "Journal of Safety Research" in r]
check(len(jsr) == 3, f"JSR self-citations {len(jsr)} != 3")
check(any("Räsänen" in r for r in jsr) and any("Rodríguez-Acosta" in r for r in jsr) and any("Scott" in r for r in jsr),
      "JSR self-citation identities")
body = text.split("## References", 1)[0]
for surname in ["Bachelet", "Castaldo", "Coelho", "Eurostat", "Fuentes-Bargues", "Gústafsson",
                "Isik", "Jarl", "Kreshpaj", "Lombardi", "Molinero-Ruiz", "Räsänen",
                "Rodríguez-Acosta", "Salminen", "Scott", "Takala", "von Elm"]:
    check(surname in body, f"reference {surname} not cited in body")

# 4. Table count and figure legend count
check(len(re.findall(r"^### Table \d+\.", text, re.M)) == 7, "table count != 7")
check(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "figure legend count != 5")

# 5. Forbidden drafting residue
for bad in ["TODO", "TBD", "XXX", "N/Aplaceholder"]:
    check(bad not in text, f"residue {bad}")

print(f"abstract_words={aw}")
print(f"references={len(refs)} jsr_self_citations={len(jsr)}")
print(f"FAILS {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
