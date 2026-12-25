# -*- coding: utf-8 -*-
"""Numeric and citation assertions for Manuscript_draft_v0.3.md (round-011 candidate 1)."""
import json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S2 = os.path.join(BASE, "阶段2-Eurostat工位类型")
S3 = os.path.join(BASE, "阶段3-Eurostat工位类型")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
add = json.load(open(os.path.join(S3, "results_v02_addendum.json"), encoding="utf-8"))
text = open(os.path.join(S3, "Manuscript_draft_v0.3.md"), encoding="utf-8").read()
norm = text.replace("\u2212", "-").replace("\u2013", "-")
fails = []

def check(cond, msg):
    if not cond:
        fails.append(msg)

def pct(x, nd=2):
    return f"{x * 100:.{nd}f}"

def has(s):
    return s in norm

# 1. Header, abstract length, title and journal
check("DRAFT v0.3" in text, "missing DRAFT v0.3 header")
check("Journal of Safety Research" in text, "missing target journal")
m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Key words", text, re.S)
check(m is not None, "abstract block not found")
abstract = m.group(1) if m else ""
aw = len(abstract.split())
check(150 <= aw <= 250, f"abstract word count {aw} outside 150-250")
check(aw == 242, f"abstract word count {aw} != 242")
check(len(re.findall(r"Key words", text)) == 1, "keywords block issue")

# 2. Core numbers from stage 2 JSON present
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

for sev in ["D_GE4", "FAT"]:
    c = t2["pooled_main_2014_2024"][sev]["src"]["categories"]["OCC_MOB_JRNY"]
    check(has(pct(c["median"])), f"pooled {sev} OCC median missing")
    check(c["n"] in (222, 217), "pooled n unexpected")
    check(has(pct(c["q1"])) and has(pct(c["q3"])), f"pooled {sev} IQR missing")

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
check(has("-31.10"), "USU_IN 2024 median missing")
check(has("-38.27") and has("-21.31"), "USU_IN 2024 CI missing")

c_f = res["table4_paired_change"]["FAT"]["by_cat"]["OCC_MOB_JRNY"]
c_d = res["table4_paired_change"]["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]
check(c_f["n"] == 19 and c_f["n_pos"] == 12 and c_f["n_neg"] == 7, "P2 counts")
check(has("+6.45"), "P2 median +6.45 missing")
check(has("-5.85") and has("24.45"), "P2 CI missing")
check(c_d["n"] == 19 and c_d["n_pos"] == 9 and c_d["n_neg"] == 10, "P3 counts")
check(has("-0.68"), "P3 median -0.68 missing")
check(has("-1.36") and has("2.99"), "P3 CI missing")

# 3. v0.2 addendum numbers
rc = add["rank_correlation_country_level"]
for key, rho_s, ns in [("2014_D_GE4", "0.9947", "n = 19"), ("2014_FAT", "0.9982", "n = 19"),
                       ("2024_D_GE4", "0.9977", "n = 22"), ("2024_FAT", "0.9792", "n = 23")]:
    check(f"{rc[key]['spearman_rho']:.4f}" == rho_s, f"addendum rho {key}")
    check(has(rho_s), f"rho {rho_s} missing in manuscript")
check(has("Spearman rank correlation"), "rank correlation wording missing")
check("ρ = 1.0" not in norm and "rank correlation between the two denominators was 1.0" not in norm,
      "old rho=1.0 claim still present")

# worst-case bounds
for s in ["24.35", "59.38", "56.00", "25.45", "29.08", "11.46", "33.99", "21.46", "36.74",
          "16.79", "18.24", "10.17", "28.74", "15.20", "30.05"]:
    check(has(s), f"worst-case number {s} missing")
wb = add["worst_case_bounds"]
check(wb["2024"]["D_GE4"]["median_mob_upper_total"] == 24.35, "addendum upper D_GE4")
check(wb["2024"]["FAT"]["median_mob_lower_total"] == 56.0, "addendum lower FAT")
check(wb["2024"]["FAT"]["median_mob_upper_total"] == 59.38, "addendum upper FAT")
check(wb["2024"]["paired"]["median_lower_bound_diff"] == 25.45, "addendum paired lower 2024")
check(wb["2024"]["paired"]["median_upper_bound_diff"] == 29.08, "addendum paired upper 2024")
check(wb["2014"]["paired"]["median_lower_bound_diff"] == 16.79, "addendum paired lower 2014")
check(wb["2014"]["paired"]["median_upper_bound_diff"] == 18.24, "addendum paired upper 2014")
check(wb["2024"]["paired"]["n_lower_positive"] == 19, "addendum n_lower_positive 2024")
check(wb["2014"]["paired"]["n_lower_positive"] == 17, "addendum n_lower_positive 2014")

# PL exclusion impact
pl = add["pl_2014"]
check(pl["pair_diff_excluding_pl"]["median"] == 17.81, "PL exclusion median")
check(pl["pair_diff_excluding_pl"]["n"] == 17, "PL exclusion n")
check(pl["change_fat_excluding_pl"]["median"] == 6.35, "PL change median")
check(pl["change_fat_excluding_pl"]["n"] == 18, "PL change n")
for s in ["17.81", "14.06", "32.64", "6.35", "0.306", "0 of 263", "17 of 17"]:
    check(has(s), f"PL number/text {s} missing")

# Wilson intervals 2014 small fatal counts
w14 = add["wilson_fat"]["2014"]
for g, exp in [("CY", (80.0, 37.55, 96.38)), ("EE", (43.75, 23.10, 66.82)), ("LU", (30.00, 10.78, 60.32))]:
    rec = w14[g]
    check(rec["share"] == exp[0] and rec["wilson"][0] == exp[1] and rec["wilson"][1] == exp[2], f"wilson {g}")
check(has("37.55-96.38") or has("37.55–96.38"), "Wilson CY 2014 missing")
check(has("23.10-66.82") or has("23.10–66.82"), "Wilson EE 2014 missing")
check(has("10.78-60.32") or has("10.78–60.32"), "Wilson LU 2014 missing")

# threshold rationale
thr = add["threshold_summary"]
check(thr["valid_ge4_country_years"] == 239 and thr["nsp_median"] == 0.24 and thr["nsp_q3"] == 2.04, "threshold summary")
check(thr["n_gt_20pct"] == 17 and thr["share_le_20pct_of_valid"] == 92.9, "threshold counts")
for s in ["239 valid", "0.24%", "2.04%", "92.9%", "17 country-years"]:
    check(has(s), f"threshold text {s} missing")

# 4. Scope wording (P0-1) checks
check("accounted for a minority of recorded" not in norm, "old minority/majority phrasing present")
check("58.33% of fatal accidents occurred" not in norm, "old 58.33% of fatal accidents phrasing present")
check("median country share of occasional or mobile workstations within the three classified categories" in norm,
      "discussion scope phrase missing")
check("reported-total denominator: 23.56% and 56.00%" in norm, "abstract reported-total comparison missing")

# 5. References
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

# 6. Tables, figure legends, supplementary pointers
check(len(re.findall(r"^### Table \d+\.", text, re.M)) == 7, "table count != 7")
check(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "figure legend count != 5")
check("S13 Worst-case allocation" in text, "Table 7 S13 missing")
check("Table 6 is restricted to sex, age and the 12 NACE sectors" in text, "reduced Table 6 note missing")
for s in ["Supplementary Table S1", "Supplementary Table S2", "Supplementary Table S3",
          "Supplementary Table S4", "Supplementary_Analysis_plan_20261225.md"]:
    check(s in text, f"supplementary pointer {s} missing")
for fn in ["Supplementary_Table_S1_2024_country_level.md", "Supplementary_Table_S2_2014_country_level.md",
           "Supplementary_Table_S3_full_subgroups_2024.md", "Supplementary_Table_S4_threshold_bounds.md",
           "Supplementary_Analysis_plan_20261225.md"]:
    check(os.path.exists(os.path.join(S3, fn)), f"supplementary file missing: {fn}")
s3txt = open(os.path.join(S3, "Supplementary_Table_S3_full_subgroups_2024.md"), encoding="utf-8").read()
check(len(re.findall(r"^\| [A-U] \|", s3txt, re.M)) == 21, "S3 sector rows != 21")
check("| UNK |" in s3txt, "S3 UNK row missing")

# 7. Forbidden drafting residue
for bad in ["TODO", "TBD", "XXX", "N/Aplaceholder"]:
    check(bad not in text, f"residue {bad}")



# 8. P2 items of v0.2 Gate B re-review (对抗自审_v02.md) addressed in v0.3
check("Not reporting or all NSP column of Table 1" in text, "P2-3 Table 1 wording not aligned")
check("all expressed on the reported fatal total denominator" in text, "P2-2 reported-total denominator wording missing in 3.1")
check("proportions of reported fatal accidents at occasional or mobile workstations (reported fatal total denominator)" in text,
      "P2-2 reported-total denominator wording missing in 3.3")
check("Sector J has 8 main-sample countries for FAT" in text, "P2-1 sector J pointer missing")
check("Supplementary Table S3 rather than in Table 6" in text, "P2-1 S3 pointer missing")
check("an earlier working-draft value derived from category medians was not submitted or published" in text,
      "P2-4 rank correlation correction note missing")
check("Country-years in which all categories were recorded as no information" not in text,
      "old P2-3 wording still present")
check("internal review draft; author block and declarations to be finalised." in text, "header present")
check("Internal working draft v0.3" in text, "footer v0.3 missing")
# P2 numbers unchanged from v0.2
check("41.22" in norm and "8 main-sample countries for FAT" in text, "J 41.22 / FAT n=8")

print(f"abstract_words={aw}")
print(f"references={len(refs)} jsr_self_citations={len(jsr)}")
print(f"FAILS {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
