# -*- coding: utf-8 -*-
"""Compute v0.2 revision addendum statistics for round-011 candidate 1 (hsw_ph3_01).

Outputs:
  - results_v02_addendum.json (all new numbers, self-asserted)
  - Supplementary_Table_S1_2024_country_level.md
  - Supplementary_Table_S2_2014_country_level.md
  - Supplementary_Table_S4_threshold_bounds.md

Reads stage 2 panel CSV and results_stage2.json only; does not modify stage 2 files.
"""
import csv, json, os, math
import numpy as np
from scipy.stats import spearmanr

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 论文流水线
S2 = os.path.join(BASE, "阶段2-Eurostat工位类型")
S3 = os.path.join(BASE, "阶段3-Eurostat工位类型")
SEED = 20261225
B = 2000
Z = 1.959963984540054

panel = list(csv.DictReader(open(os.path.join(S2, "wrkstat_panel.csv"), encoding="utf-8-sig")))
res2 = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
assert len(panel) == 341

def f(r, k):
    v = r[k]
    return 0.0 if v in ("", None) else float(v)

def q(a, p):
    # same index-based method as stage 2 (numpy linear interpolation not used; use sorted index)
    a = sorted(a)
    n = len(a)
    if n == 0:
        return None
    idx = p * (n - 1)
    lo = int(math.floor(idx)); hi = int(math.ceil(idx))
    if lo == hi:
        return a[lo]
    return a[lo] + (a[hi] - a[lo]) * (idx - lo)

def median(a):
    return q(a, 0.5)

def bootstrap_median_ci(vals, seed):
    vals = np.asarray(vals, dtype=float)
    n = len(vals)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(B, n))
    meds = np.median(vals[idx], axis=1)
    return [round(float(np.percentile(meds, 2.5)) * 100, 2),
            round(float(np.percentile(meds, 97.5)) * 100, 2)]

def wilson(k, n, z=Z):
    if n <= 0:
        return None
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / den
    return [round(max(0.0, centre - half) * 100, 2), round(min(1.0, centre + half) * 100, 2)]

out = {}

# ---------- 1. Country-level rank correlation between denominators ----------
rc = {}
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        rows = [r for r in panel if r["year"] == yr and r["main_" + {"D_GE4": "ge4", "FAT": "fat"}[sev]] == "1"]
        a = [f(r, "src_mob_" + {"D_GE4": "ge4", "FAT": "fat"}[sev]) for r in rows]
        b = [f(r, "share_mob_" + {"D_GE4": "ge4", "FAT": "fat"}[sev]) for r in rows]
        rho, p = spearmanr(a, b)
        rc[f"{yr}_{sev}"] = {"n": len(rows), "spearman_rho": round(float(rho), 6),
                             "p": float(p),
                             "countries": sorted(r["geo"] for r in rows)}
out["rank_correlation_country_level"] = rc

# ---------- 2. Worst-case bounds for unclassified (NSP + residual) ----------
# Under the reported-total denominator:
#   lower(OCC) = n_mob / TOTAL          (all NSP + residual assigned to USU_IN)
#   upper(OCC) = (n_mob + NSP + resid) / TOTAL (all NSP + residual assigned to OCC_MOB_JRNY)
# Same for USU_IN. Residual = TOTAL - sum3 - NSP (clipped at 0 if tiny float noise).
wc = {}
for yr in ("2014", "2024"):
    wc[yr] = {}
    for sev in ("D_GE4", "FAT"):
        s = {"D_GE4": "ge4", "FAT": "fat"}[sev]
        rows = [r for r in panel if r["year"] == yr and r["main_" + s] == "1"]
        rec = {"n": len(rows), "per_country": {}}
        lo_o, up_o, lo_u, up_u, obs_o, obs_u = [], [], [], [], [], []
        for r in rows:
            T = f(r, "total_" + s); N = f(r, "nsp_" + s); R = max(0.0, f(r, "resid_" + s))
            nm = f(r, "n_mob_" + s); nu = f(r, "n_usu_" + s)
            lo = nm / T; up = (nm + N + R) / T
            lu = nu / T; uu = (nu + N + R) / T
            rec["per_country"][r["geo"]] = {
                "n_mob": nm, "n_usu": nu, "total": T, "nsp": N, "resid": R,
                "obs_mob_share_main": round(f(r, "src_mob_" + s) * 100, 2),
                "mob_lower_total": round(lo * 100, 2), "mob_upper_total": round(up * 100, 2),
                "usu_lower_total": round(lu * 100, 2), "usu_upper_total": round(uu * 100, 2),
                "nsp_share": round(f(r, "nsp_share_" + s) * 100, 2),
            }
            lo_o.append(lo); up_o.append(up); obs_o.append(f(r, "src_mob_" + s))
            lo_u.append(lu); up_u.append(uu); obs_u.append(f(r, "src_usu_" + s))
        rec["median_obs_mob_main"] = round(median(obs_o) * 100, 2)
        rec["median_mob_lower_total"] = round(median(lo_o) * 100, 2)
        rec["median_mob_upper_total"] = round(median(up_o) * 100, 2)
        rec["median_obs_usu_main"] = round(median(obs_u) * 100, 2)
        rec["median_usu_lower_total"] = round(median(lo_u) * 100, 2)
        rec["median_usu_upper_total"] = round(median(up_u) * 100, 2)
        rec["median_mob_lower_ci"] = bootstrap_median_ci(lo_o, SEED)
        rec["median_mob_upper_ci"] = bootstrap_median_ci(up_o, SEED)
        rec["n_mob_upper_gt_median_obs"] = int(sum(1 for x, y in zip(up_o, obs_o) if x > y))
        rec["n_mob_lower_lt_median_obs"] = int(sum(1 for x, y in zip(lo_o, obs_o) if x < y))
        wc[yr][sev] = rec

# paired differences 2024 and 2014: conservative bounds
for yr in ("2014", "2024"):
    pair = [r for r in panel if r["year"] == yr and r["main_pair"] == "1"]
    obs, lo_d, hi_d = [], [], []
    for r in pair:
        # D_GE4
        Tg = f(r, "total_ge4"); Ng = f(r, "nsp_ge4"); Rg = max(0.0, f(r, "resid_ge4"))
        nmg = f(r, "n_mob_ge4"); ngg = f(r, "sum3_ge4")
        Tg2 = f(r, "total_fat"); Nf = f(r, "nsp_fat"); Rf = max(0.0, f(r, "resid_fat"))
        nmf = f(r, "n_mob_fat"); nff = f(r, "sum3_fat")
        obs.append(nmf / nff - nmg / ngg)
        # most conservative lower: FAT min - D_GE4 max
        lo_d.append(nmf / Tg2 - (nmg + Ng + Rg) / Tg)
        # most conservative upper: FAT max - D_GE4 min
        hi_d.append((nmf + Nf + Rf) / Tg2 - nmg / Tg)
    wc[yr]["paired"] = {
        "n": len(pair),
        "median_obs_diff": round(median(obs) * 100, 2),
        "median_lower_bound_diff": round(median(lo_d) * 100, 2),
        "median_upper_bound_diff": round(median(hi_d) * 100, 2),
        "lower_ci": bootstrap_median_ci(lo_d, SEED),
        "upper_ci": bootstrap_median_ci(hi_d, SEED),
        "n_lower_positive": int(sum(1 for x in lo_d if x > 0)),
        "n_upper_negative": int(sum(1 for x in hi_d if x < 0)),
    }
out["worst_case_bounds"] = wc

# ---------- 3. Wilson intervals for fatal main-sample country-years ----------
wil = {}
for yr in ("2014", "2024"):
    s = "fat"
    rows = [r for r in panel if r["year"] == yr and r["main_" + s] == "1"]
    rec = {}
    for r in rows:
        k = f(r, "n_mob_" + s); n = f(r, "total_" + s)
        rec[r["geo"]] = {"k": k, "n": n, "share": round(k / n * 100, 2),
                         "wilson": wilson(k, n)}
    wil[yr] = rec
out["wilson_fat"] = wil
out["wilson_small_2014"] = {g: v for g, v in wil["2014"].items() if v["n"] < 20}
out["wilson_small_2024"] = {g: v for g, v in wil["2024"].items() if v["n"] < 20}

# ---------- 4. PL 2014 exclusion statistics (from stage 2 s9) ----------
s9 = res2["table7_sensitivity"]["s9_pl_zero_exclusion"]
out["pl_2014"] = {
    "pair_diff_excluding_pl": {
        "n": s9["paired_diff_2014_excluding_pl"]["n"],
        "median": round(s9["paired_diff_2014_excluding_pl"]["median"] * 100, 2),
        "q1": round(s9["paired_diff_2014_excluding_pl"]["q1"] * 100, 2),
        "q3": round(s9["paired_diff_2014_excluding_pl"]["q3"] * 100, 2),
        "boot_ci": [round(x * 100, 2) for x in s9["paired_diff_2014_excluding_pl"]["boot_ci"]],
        "n_pos": s9["paired_diff_2014_excluding_pl"]["n_pos"],
        "n_neg": s9["paired_diff_2014_excluding_pl"]["n_neg"],
        "wilcoxon_p": s9["paired_diff_2014_excluding_pl"]["wilcoxon"]["p"],
    },
    "change_fat_excluding_pl": {
        "n": s9["change_fat_2014_2024_excluding_pl"]["n"],
        "median": round(s9["change_fat_2014_2024_excluding_pl"]["median"] * 100, 2),
        "boot_ci": [round(x * 100, 2) for x in s9["change_fat_2014_2024_excluding_pl"]["boot_ci"]],
        "wilcoxon_p": s9["change_fat_2014_2024_excluding_pl"]["wilcoxon"]["p"],
        "n_pos": s9["change_fat_2014_2024_excluding_pl"]["n_pos"],
        "n_neg": s9["change_fat_2014_2024_excluding_pl"]["n_neg"],
    },
    "pl_2014_fat_mob": s9["pl_2014_fat_mob"],
    "pl_2014_fat_total": s9["pl_2014_fat_total"],
}

# ---------- 5. NSP threshold rationale summary ----------
valid_all = [r for r in panel if r["valid_ge4"] == "1"]
nsp_valid = [f(r, "nsp_share_ge4") for r in valid_all]
def tukey_q1q3(vals):
    sv = sorted(vals); n = len(sv)
    return float(np.median(sv[: n // 2])), float(np.median(sv[(n + 1) // 2:]))
q1_n, q3_n = tukey_q1q3(nsp_valid)
has_all_nsp = sum(1 for r in panel if r["has_data"] == "1" and f(r, "sum3_ge4") == 0)
thr = {
    "valid_ge4_country_years": len(valid_all),
    "nsp_median": round(median(nsp_valid) * 100, 2),
    "nsp_q1": round(q1_n * 100, 2),
    "nsp_q3": round(q3_n * 100, 2),
    "n_le_5pct": int(sum(1 for x in nsp_valid if x <= 0.05)),
    "n_le_10pct": int(sum(1 for x in nsp_valid if x <= 0.10)),
    "n_le_20pct": int(sum(1 for x in nsp_valid if x <= 0.20)),
    "n_gt_20pct": int(sum(1 for x in nsp_valid if x > 0.20)),
    "n_eq_100pct": has_all_nsp,
    "share_le_20pct_of_valid": round(sum(1 for x in nsp_valid if x <= 0.20) / len(valid_all) * 100, 1),
}
out["threshold_summary"] = thr

# ---------- self assertions ----------
assert rc["2014_D_GE4"]["n"] == 19 and rc["2014_FAT"]["n"] == 19
assert rc["2024_D_GE4"]["n"] == 22 and rc["2024_FAT"]["n"] == 23
assert abs(rc["2014_D_GE4"]["spearman_rho"] - 0.9947) < 0.0002, rc["2014_D_GE4"]
assert abs(rc["2014_FAT"]["spearman_rho"] - 0.9982) < 0.0002, rc["2014_FAT"]
assert abs(rc["2024_D_GE4"]["spearman_rho"] - 0.9977) < 0.0002, rc["2024_D_GE4"]
assert abs(rc["2024_FAT"]["spearman_rho"] - 0.9792) < 0.0002, rc["2024_FAT"]
assert wilson(1, 5) == [3.62, 62.45]
assert wilson(7, 14) == [26.80, 73.2]
assert wilson(3, 4) == [30.06, 95.44]
assert wc["2024"]["paired"]["n"] == 22 and wc["2014"]["paired"]["n"] == 18
assert wc["2024"]["D_GE4"]["n"] == 22 and wc["2024"]["FAT"]["n"] == 23
assert wc["2014"]["D_GE4"]["n"] == 19 and wc["2014"]["FAT"]["n"] == 19
assert thr["n_le_20pct"] + thr["n_gt_20pct"] == thr["valid_ge4_country_years"]

json.dump(out, open(os.path.join(S3, "results_v02_addendum.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

# ---------- Supplementary tables S1 and S2 (country-level) ----------
def fmt(v, nd=1):
    return f"{v:.{nd}f}"

def write_country_table(yr, fname):
    lines = [f"# Supplementary Table {'S1' if yr == '2024' else 'S2'}. Country-level workstation composition, main samples, {yr}", ""]
    lines.append("Main sample = valid country-year with no-information share (NSP/TOTAL) at most 20%. Shares of the three classified categories (USU_IN, OCC_MOB_JRNY, OTH) use their sum as denominator; reported-total shares use TOTAL. Bounds assign all NSP and residual counts to OCC_MOB_JRNY (upper) or to USU_IN (lower). Wilson 95% intervals apply to fatal OCC_MOB_JRNY counts over the reported fatal total (FAT rows only). Residual = TOTAL minus three-category sum minus NSP.")
    lines.append("")
    for sev in ("D_GE4", "FAT"):
        s = {"D_GE4": "ge4", "FAT": "fat"}[sev]
        rows = sorted([r for r in panel if r["year"] == yr and r["main_" + s] == "1"], key=lambda r: r["geo"])
        lines.append(f"## Panel {1 if sev == 'D_GE4' else 2}. {sev} (n = {len(rows)} countries)")
        lines.append("")
        lines.append("| Country | TOTAL | NSP | NSP % | Three-class sum | Coverage % | USU_IN % | OCC_MOB_JRNY % | OTH % | OCC_MOB_JRNY, reported total % | Worst-case lower % | Worst-case upper % | Wilson 95% CI (fatal only) |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            g = r["geo"]
            T = f(r, "total_" + s); N = f(r, "nsp_" + s); S = f(r, "sum3_" + s)
            cov = S / T * 100 if T else 0
            w = wc[yr][sev]["per_country"][g]
            wi = ""
            if sev == "FAT":
                wk = wil[yr][g]
                wi = f"{wk['wilson'][0]:.2f}–{wk['wilson'][1]:.2f}" if wk["wilson"] else ""
            lines.append("| {} | {:.0f} | {:.0f} | {:.2f} | {:.0f} | {:.2f} | {:.2f} | {:.2f} | {:.2f} | {:.2f} | {:.2f} | {:.2f} | {} |".format(
                g, T, N, w["nsp_share"], S, cov,
                f(r, "src_usu_" + s) * 100, f(r, "src_mob_" + s) * 100, f(r, "src_oth_" + s) * 100,
                (f(r, "n_mob_" + s) / T * 100) if T else 0,
                w["mob_lower_total"], w["mob_upper_total"], wi))
        lines.append("")
    open(os.path.join(S3, fname), "w", encoding="utf-8").write("\n".join(lines))

write_country_table("2024", "Supplementary_Table_S1_2024_country_level.md")
write_country_table("2014", "Supplementary_Table_S2_2014_country_level.md")

# ---------- Supplementary Table S4: thresholds, bounds, correlations ----------
lines = ["# Supplementary Table S4. Data-quality thresholds, worst-case bounds and denominator rank agreement", ""]
lines.append("## Panel A. No-information share among valid country-years (D_GE4, 2014–2024)")
lines.append("")
lines.append(f"- Valid D_GE4 country-years: {thr['valid_ge4_country_years']}")
lines.append(f"- No-information share: median {thr['nsp_median']}%, Q1 {thr['nsp_q1']}%, Q3 {thr['nsp_q3']}%")
lines.append(f"- Country-years with NSP share at most 5%: {thr['n_le_5pct']}; at most 10%: {thr['n_le_10pct']}; at most 20%: {thr['n_le_20pct']} ({thr['share_le_20pct_of_valid']}% of valid); above 20%: {thr['n_gt_20pct']}; all categories NSP (100%): {thr['n_eq_100pct']}")
lines.append("")
lines.append("## Panel B. Worst-case bounds for OCC_MOB_JRNY (reported-total denominator)")
lines.append("")
lines.append("| Year | Severity | n | Observed median, classified denominator (%) | Median lower bound (%) | Median upper bound (%) | Lower bound bootstrap 95% CI | Upper bound bootstrap 95% CI |")
lines.append("|---|---|---|---|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        w = wc[yr][sev]
        lines.append(f"| {yr} | {sev} | {w['n']} | {w['median_obs_mob_main']:.2f} | {w['median_mob_lower_total']:.2f} | {w['median_mob_upper_total']:.2f} | {w['median_mob_lower_ci'][0]:.2f}–{w['median_mob_lower_ci'][1]:.2f} | {w['median_mob_upper_ci'][0]:.2f}–{w['median_mob_upper_ci'][1]:.2f} |")
lines.append("")
lines.append("## Panel C. Worst-case bounds for the FAT minus D_GE4 paired difference (percentage points)")
lines.append("")
lines.append("| Year | n pairs | Observed median difference | Conservative lower bound (FAT lower minus D_GE4 upper) | Conservative upper bound (FAT upper minus D_GE4 lower) | Lower bound 95% CI | Upper bound 95% CI | Pairs with lower bound > 0 |")
lines.append("|---|---|---|---|---|---|---|---|")
for yr in ("2014", "2024"):
    p = wc[yr]["paired"]
    lines.append(f"| {yr} | {p['n']} | {p['median_obs_diff']:+.2f} | {p['median_lower_bound_diff']:+.2f} | {p['median_upper_bound_diff']:+.2f} | {p['lower_ci'][0]:+.2f} to {p['lower_ci'][1]:+.2f} | {p['upper_ci'][0]:+.2f} to {p['upper_ci'][1]:+.2f} | {p['n_lower_positive']} |")
lines.append("")
lines.append("## Panel D. Country-level Spearman rank correlation between classified-denominator and reported-total denominator OCC_MOB_JRNY shares")
lines.append("")
lines.append("| Year | Severity | n countries | Spearman rho |")
lines.append("|---|---|---|---|")
for yr in ("2014", "2024"):
    for sev in ("D_GE4", "FAT"):
        v = rc[f"{yr}_{sev}"]
        lines.append(f"| {yr} | {sev} | {v['n']} | {v['spearman_rho']:.4f} |")
lines.append("")
lines.append("## Panel E. 2014 Polish fatal country-year (excluded sensitivity)")
lines.append("")
lines.append(f"Observed OCC_MOB_JRNY share for Poland 2014 FAT: {out['pl_2014']['pl_2014_fat_mob']:.0f}% (0 of {out['pl_2014']['pl_2014_fat_total']:.0f} fatal accidents). Excluding Poland: 2014 FAT minus D_GE4 paired difference +{out['pl_2014']['pair_diff_excluding_pl']['median']:.2f} pp (n = {out['pl_2014']['pair_diff_excluding_pl']['n']}; bootstrap 95% CI {out['pl_2014']['pair_diff_excluding_pl']['boot_ci'][0]:.2f}–{out['pl_2014']['pair_diff_excluding_pl']['boot_ci'][1]:.2f}; {out['pl_2014']['pair_diff_excluding_pl']['n_pos']}/{out['pl_2014']['pair_diff_excluding_pl']['n']} positive; Wilcoxon p < 0.001); 2014–2024 FAT paired change +{out['pl_2014']['change_fat_excluding_pl']['median']:.2f} pp (n = {out['pl_2014']['change_fat_excluding_pl']['n']}; p = {out['pl_2014']['change_fat_excluding_pl']['wilcoxon_p']:.3f}).")
lines.append("")
open(os.path.join(S3, "Supplementary_Table_S4_threshold_bounds.md"), "w", encoding="utf-8").write("\n".join(lines))

print(json.dumps({
    "rank_correlation": {k: {"n": v["n"], "rho": v["spearman_rho"]} for k, v in rc.items()},
    "bounds_2024": {s: {k: wc["2024"][s][k] for k in ("n", "median_obs_mob_main", "median_mob_lower_total", "median_mob_upper_total")} for s in ("D_GE4", "FAT")},
    "paired_bounds": {yr: wc[yr]["paired"] for yr in ("2014", "2024")},
    "wilson_small_2014": out["wilson_small_2014"],
    "wilson_small_2024": out["wilson_small_2024"],
    "threshold": thr,
}, ensure_ascii=False, indent=1))
