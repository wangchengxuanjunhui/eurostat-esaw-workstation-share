# -*- coding: utf-8 -*-
"""round-011 候选 1（Eurostat ESAW 工位类型构成与严重度梯度 hsw_ph3_01）阶段 2 面板构建。

离线只读 `../阶段1-Eurostat工位类型/_cache/hsw_ph3_01_NR_all.json`（Eurostat API 2026-12-25 取数，
unit=NR, sex=T, age=TOTAL, nace_r2=TOTAL, severity=D_GE4 与 FAT, time 2014-2024）。
输出：
  wrkstat_panel.csv          31 国 × 2014–2024 国年面板（341 行）
  dict_meta.json             维度、编码、旗标、样本计数与 EU 汇总元数据（供数据字典引用）
  results_stage2_build.json  与阶段 1 JSON 对账的断言与样本计数
主分母为三个已指明工位类型（USU_IN + OCC_MOB_JRNY + OTH）合计 `sum3`（字段 `src_*`），
官方上报 TOTAL 为敏感性分母（字段 `share_*`）。不改任何稿件、台账或锁。
"""
import csv
import json
import statistics as st
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "阶段1-Eurostat工位类型"
CACHE = S1 / "_cache" / "hsw_ph3_01_NR_all.json"
STAGE1_JSON = S1 / "stage1_wrkstat_check.json"
PANEL = HERE / "wrkstat_panel.csv"
META = HERE / "dict_meta.json"
OUT = HERE / "results_stage2_build.json"

SPEC = ["USU_IN", "OCC_MOB_JRNY", "OTH"]
SHORT = {"USU_IN": "usu", "OCC_MOB_JRNY": "mob", "OTH": "oth"}
SEVS = ["D_GE4", "FAT"]
SEV_TAG = {"D_GE4": "ge4", "FAT": "fat"}
THR_TAG = {0.20: "main", 0.10: "nsp10", 0.05: "nsp05"}

chk = {"total": 0, "failed": 0, "items": []}


def need(cond, msg):
    chk["total"] += 1
    if not cond:
        chk["failed"] += 1
    chk["items"].append({"ok": bool(cond), "msg": msg})
    return cond


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        idx = {k: i for i, k in enumerate(idx)} if isinstance(idx, list) else idx
        rev[dim] = {i: n for n, i in idx.items()}
    recs, status = {}, {}
    for src, dst in ((d.get("value", {}), recs), (d.get("status", {}), status)):
        for k, v in src.items():
            pos = int(k)
            rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
            dst[(rec["severity"], rec["wrkstat"], rec["geo"], rec["time"])] = v
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def med(vals):
    return round(st.median(vals), 4) if vals else None


def q1q3(vals):
    vals = sorted(vals)
    if len(vals) < 4:
        return None, None
    n = len(vals)
    lo = vals[: n // 2]
    hi = vals[(n + 1) // 2:]
    return round(st.median(lo), 4), round(st.median(hi), 4)


def main():
    raw = json.loads(CACHE.read_text(encoding="utf-8"))
    recs, status, labs = unpack(raw)
    geo_labs = labs["geo"]
    geo_agg = sorted(g for g in geo_labs if g in ("EU27_2020", "EU27_2007", "EU28"))
    countries = sorted(g for g in geo_labs if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK"))
    years = sorted(y for y in labs["time"] if y.isdigit())
    need(len(countries) == 31, "31 country codes")
    need(len(years) == 11 and years[0] == "2014" and years[-1] == "2024", "years 2014-2024")
    need(geo_agg == ["EU27_2007", "EU27_2020", "EU28"], "3 EU aggregate codes")

    idx = {}
    flag_by = {}
    for (sev, w, g, y), v in recs.items():
        if g not in countries:
            continue
        idx.setdefault(sev, {}).setdefault(y, {}).setdefault(g, {})[w] = float(v)

    # 旗标按严重度 × 国家 × 年份合并所有 wrkstat 单元格的旗标字符
    for (sev, w, g, y), fl in status.items():
        if g not in countries or not fl:
            continue
        flag_by.setdefault((sev, g, y), set()).update(str(fl).split())

    rows = {}
    for y in years:
        for g in countries:
            rows[(g, y)] = {"geo": g, "year": int(y)}

    meta_stats = {}

    for sev in SEVS:
        tag = SEV_TAG[sev]
        for y in years:
            dg = idx.get(sev, {}).get(y, {})
            for g in countries:
                row = rows[(g, y)]
                dd = dg.get(g)
                flags = flag_by.get((sev, g, y), set())
                row["flag_b_" + tag] = 1 if "b" in flags else 0
                row["flag_e_" + tag] = 1 if "e" in flags else 0
                if not dd:
                    # 该国年该严重度无任何单元格（如 UK 2019 起）
                    for c in ["total", "sum3", "nsp", "resid"]:
                        row[c + "_" + tag] = None
                    for s in ("usu", "mob", "oth"):
                        row["n_" + s + "_" + tag] = None
                        row["src_" + s + "_" + tag] = None
                        row["share_" + s + "_" + tag] = None
                    row["nsp_share_" + tag] = None
                    row["cov_" + tag] = None
                    row["valid_" + tag] = 0
                    for thr in THR_TAG.values():
                        row[thr + "_" + tag] = 0
                    continue
                T = dd.get("TOTAL")
                nsp = dd.get("NSP", 0.0) or 0.0
                cats = {c: (dd.get(c) or 0.0) for c in SPEC}
                ssum = sum(cats.values())
                row["total_" + tag] = T if T is not None else None
                row["nsp_" + tag] = nsp
                row["n_" + SHORT["USU_IN"] + "_" + tag] = cats["USU_IN"]
                row["n_" + SHORT["OCC_MOB_JRNY"] + "_" + tag] = cats["OCC_MOB_JRNY"]
                row["n_" + SHORT["OTH"] + "_" + tag] = cats["OTH"]
                row["sum3_" + tag] = ssum
                valid = T is not None and T > 0 and ssum > 0
                row["valid_" + tag] = 1 if valid else 0
                if T is not None and T > 0:
                    nsp_share = round(nsp / T, 4)
                    row["nsp_share_" + tag] = nsp_share
                    row["cov_" + tag] = round(ssum / T, 4)
                    row["resid_" + tag] = round(T - ssum - nsp, 4)
                else:
                    row["nsp_share_" + tag] = None
                    row["cov_" + tag] = None
                    row["resid_" + tag] = None
                for c in SPEC:
                    s = SHORT[c]
                    row["share_" + s + "_" + tag] = round(cats[c] / T, 8) if (T and T > 0) else None
                    row["src_" + s + "_" + tag] = round(cats[c] / ssum, 8) if valid else None
                for thr, tname in THR_TAG.items():
                    ok = valid and row["nsp_share_" + tag] is not None and row["nsp_share_" + tag] <= thr
                    row[tname + "_" + tag] = 1 if ok else 0

    # 配对与 FAT 计数门槛标记
    for (g, y), row in rows.items():
        for thr, tname in THR_TAG.items():
            row[tname + "_pair"] = 1 if (row[tname + "_ge4"] and row[tname + "_fat"]) else 0
        fat = row["total_fat"]
        row["fat_ge20"] = 1 if (row["valid_fat"] and fat is not None and fat >= 20) else 0
        row["fat_ge10"] = 1 if (row["valid_fat"] and fat is not None and fat >= 10) else 0
        row["main_fat_ge20"] = 1 if (row["main_fat"] and row["fat_ge20"]) else 0
        row["main_fat_ge10"] = 1 if (row["main_fat"] and row["fat_ge10"]) else 0
        row["flag_b_pair"] = 1 if (row["flag_b_ge4"] or row["flag_b_fat"]) else 0

    # ---------------- 与阶段 1 对账 ----------------
    s1 = json.loads(STAGE1_JSON.read_text(encoding="utf-8"))
    need(sorted(s1["geo_codes"]) == countries, "countries equal stage1 geo_codes")
    need(sorted(s1["years_in_response"]) == years, "years equal stage1")

    # 旗标计数核对
    for sev in SEVS:
        tag = SEV_TAG[sev]
        for y in years:
            cnt = sum(1 for g in countries if rows[(g, y)]["flag_b_" + tag])
            need(cnt == s1["by_year"][y][sev]["flag_b_country_years"],
                 "flag_b %s %s count %d == stage1 %d" % (sev, y, cnt, s1["by_year"][y][sev]["flag_b_country_years"]))
    total_b_ge4 = sum(1 for g in countries for y in years if rows[(g, y)]["flag_b_ge4"])
    total_b_fat = sum(1 for g in countries for y in years if rows[(g, y)]["flag_b_fat"])
    total_b_pair = sum(1 for g in countries for y in years if rows[(g, y)]["flag_b_pair"])
    s1_b_ge4 = sum(s1["by_year"][y]["D_GE4"]["flag_b_country_years"] for y in years)
    s1_b_fat = sum(s1["by_year"][y]["FAT"]["flag_b_country_years"] for y in years)
    need(total_b_ge4 == s1_b_ge4, "flag_b_ge4 total %d == stage1 %d" % (total_b_ge4, s1_b_ge4))
    need(total_b_fat == s1_b_fat, "flag_b_fat total %d == stage1 %d" % (total_b_fat, s1_b_fat))
    need(total_b_pair == sum(1 for g in countries for y in years if rows[(g, y)]["flag_b_ge4"] or rows[(g, y)]["flag_b_fat"]),
         "flag_b_pair count %d equals union of per-severity b flags" % total_b_pair)
    need(total_b_pair <= total_b_ge4 + total_b_fat, "flag_b_pair %d <= sum of per-severity counts" % total_b_pair)

    # 主口径阈值集、中位数、配对与变化逐项核对
    m = s1["specified_main"]
    for thr, tname in THR_TAG.items():
        key = "nsp_le_%02d" % int(round(thr * 100))
        rec = m[key]
        for y in ["2014", "2024"]:
            for sev in SEVS:
                tag = SEV_TAG[sev]
                sr = rec["%s_%s" % (y, sev)]
                kept = sorted(g for g in countries if rows[(g, y)][tname + "_" + tag])
                need(kept == sr["countries"], "%s %s %s countries match stage1 (n=%d vs %d)" % (key, y, sev, len(kept), sr["n"]))
                need(len(kept) == sr["n"], "%s %s %s n match" % (key, y, sev))
                vals = [rows[(g, y)]["src_mob_" + tag] for g in kept]
                need(med(vals) == sr["mob_median"], "%s %s %s mob median %s == %s" % (key, y, sev, med(vals), sr["mob_median"]))
                need(list(q1q3(vals)) == sr["mob_iqr"], "%s %s %s mob iqr %s == %s" % (key, y, sev, list(q1q3(vals)), sr["mob_iqr"]))
                vals_u = [rows[(g, y)]["src_usu_" + tag] for g in kept]
                need(med(vals_u) == sr["usu_median"], "%s %s %s usu median match" % (key, y, sev))
                vals_o = [rows[(g, y)]["src_oth_" + tag] for g in kept]
                need(med(vals_o) == sr["oth_median"], "%s %s %s oth median match" % (key, y, sev))
                # valid 集合 = main(或阈值) + excluded_nsp
                valid_set = sorted(g for g in countries if rows[(g, y)]["valid_" + tag])
                exp_valid = sorted(set(sr["countries"]) | set(sr["excluded_nsp"]))
                need(valid_set == exp_valid, "%s %s %s valid set == main + excluded" % (key, y, sev))
                # 未报告/全 NSP 集合（阶段 1 的 nonreporting_or_zero_spec 仅含有行国家，不含无行国家）
                no_spec = sorted(g for g in countries if rows[(g, y)]["sum3_" + tag] == 0 and rows[(g, y)]["total_" + tag] is not None)
                no_row = sorted(g for g in countries if rows[(g, y)]["total_" + tag] is None)
                need(no_spec == sorted(sr["nonreporting_or_zero_spec"]),
                     "%s %s %s nonreporting set match (%d vs %d)" % (key, y, sev, len(no_spec), len(sr["nonreporting_or_zero_spec"])))
                need(sorted(valid_set + no_spec + no_row) == countries,
                     "%s %s %s valid + no_spec + no_row covers 31 countries" % (key, y, sev))
                lt20 = sorted(g for g in kept if rows[(g, y)]["total_" + tag] < 20)
                lt10 = sorted(g for g in kept if rows[(g, y)]["total_" + tag] < 10)
                need(lt20 == sr["total_lt20"], "%s %s %s total_lt20 match" % (key, y, sev))
                need(lt10 == sr["total_lt10"], "%s %s %s total_lt10 match" % (key, y, sev))
                zero_rep = sorted(g for g in kept if rows[(g, y)]["src_mob_" + tag] == 0)
                need(zero_rep == sr["mob_zero_reporting_countries"], "%s %s %s mob zero reporting match" % (key, y, sev))
            # 配对
            pr = rec["paired_%s" % y]
            pairs = sorted(g for g in countries if rows[(g, y)][tname + "_ge4"] and rows[(g, y)][tname + "_fat"])
            need(pairs == pr["countries"], "%s paired %s countries match" % (key, y))
            diffs = [rows[(g, y)]["src_mob_fat"] - rows[(g, y)]["src_mob_ge4"] for g in pairs]
            need(len(pairs) == pr["n_pairs"], "%s paired %s n match" % (key, y))
            need(med(diffs) == pr["mob_median_diff"], "%s paired %s median diff %s == %s" % (key, y, med(diffs), pr["mob_median_diff"]))
            need(list(q1q3(diffs)) == pr["mob_iqr"], "%s paired %s iqr match" % (key, y))
            need(sum(1 for x in diffs if x > 0) == pr["mob_n_pos"], "%s paired %s n_pos match" % (key, y))
            need(sum(1 for x in diffs if x < 0) == pr["mob_n_neg"], "%s paired %s n_neg match" % (key, y))
            need(sum(1 for x in diffs if x == 0) == pr["mob_n_zero"], "%s paired %s n_zero match" % (key, y))
        # 2014->2024 配对变化
        for sev in SEVS:
            tag = SEV_TAG[sev]
            cr = rec["change_%s" % sev]
            common = sorted(g for g in countries if rows[(g, "2014")][tname + "_" + tag] and rows[(g, "2024")][tname + "_" + tag])
            need(common == cr["countries"], "%s change %s countries match" % (key, sev))
            diffs = [rows[(g, "2024")]["src_mob_" + tag] - rows[(g, "2014")]["src_mob_" + tag] for g in common]
            need(med(diffs) == cr["mob_change_median"], "%s change %s median %s == %s" % (key, sev, med(diffs), cr["mob_change_median"]))
            need(list(q1q3(diffs)) == cr["mob_change_iqr"], "%s change %s iqr match" % (key, sev))
            need(sum(1 for x in diffs if x > 0) == cr["mob_n_up"], "%s change %s n_up match" % (key, sev))
            need(sum(1 for x in diffs if x < 0) == cr["mob_n_down"], "%s change %s n_down match" % (key, sev))
            need(len(common) == cr["n_countries"], "%s change %s n match" % (key, sev))

    # 逐年主样本（NSP<=20%）中位与国家数核对
    for y in years:
        for sev in SEVS:
            tag = SEV_TAG[sev]
            kept = sorted(g for g in countries if rows[(g, y)]["main_" + tag])
            yr = s1["yearly_main_nsp20"][y][sev]
            need(len(kept) == yr["n"], "yearly %s %s n %d == %d" % (y, sev, len(kept), yr["n"]))
            need(med([rows[(g, y)]["src_mob_" + tag] for g in kept]) == yr["mob_median"],
                 "yearly %s %s mob median match" % (y, sev))
            need(list(q1q3([rows[(g, y)]["src_mob_" + tag] for g in kept])) == yr["mob_iqr"],
                 "yearly %s %s mob iqr match" % (y, sev))
            need(sorted(g for g in countries if rows[(g, y)]["valid_" + tag] and not rows[(g, y)]["main_" + tag]) == yr["excluded_nsp_gt20"],
                 "yearly %s %s excluded nsp>20 match" % (y, sev))
            need(med([rows[(g, y)]["src_usu_" + tag] for g in kept]) == yr["usu_median"],
                 "yearly %s %s usu median match" % (y, sev))

    # FAT 计数门槛敏感性核对（NSP<=20% 主样本内）
    for y in ["2014", "2024"]:
        for thr in [10, 20]:
            sr = s1["sensitivity_fat_count"]["%s_fat_ge%d" % (y, thr)]
            keepF = sorted(g for g in countries if rows[(g, y)]["main_fat"] and rows[(g, y)]["total_fat"] >= thr)
            need(len(keepF) == sr["fat_n"], "fat_ge%d %s fat_n %d == %d" % (thr, y, len(keepF), sr["fat_n"]))
            valsF = [rows[(g, y)]["src_mob_fat"] for g in keepF]
            need(med(valsF) == sr["fat_mob_median"], "fat_ge%d %s fat median match" % (thr, y))
            need(list(q1q3(valsF)) == sr["fat_mob_iqr"], "fat_ge%d %s fat iqr match" % (thr, y))
            # 配对按阶段 1 口径（D main 且 F main 且 F total>=thr）
            pairs = sorted(g for g in countries if rows[(g, y)]["main_ge4"] and rows[(g, y)]["main_fat"] and rows[(g, y)]["total_fat"] >= thr)
            diffs = [rows[(g, y)]["src_mob_fat"] - rows[(g, y)]["src_mob_ge4"] for g in pairs]
            need(len(pairs) == sr["paired_n"], "fat_ge%d %s paired_n match" % (thr, y))
            need(med(diffs) == sr["paired_mob_median_diff"], "fat_ge%d %s paired median match" % (thr, y))
            if thr == 20:
                need(sorted(g for g in countries if rows[(g, y)]["main_fat_ge20"]) == keepF, "main_fat_ge20 flag matches main_fat & total>=20 %s" % y)
                need(sorted(g for g in countries if rows[(g, y)]["fat_ge20"]) == sorted(g for g in countries if rows[(g, y)]["valid_fat"] and rows[(g, y)]["total_fat"] >= 20), "fat_ge20 flag matches valid_fat & total>=20 %s" % y)
            else:
                need(sorted(g for g in countries if rows[(g, y)]["main_fat_ge10"]) == keepF, "main_fat_ge10 flag matches main_fat & total>=10 %s" % y)
                need(sorted(g for g in countries if rows[(g, y)]["fat_ge10"]) == sorted(g for g in countries if rows[(g, y)]["valid_fat"] and rows[(g, y)]["total_fat"] >= 10), "fat_ge10 flag matches valid_fat & total>=10 %s" % y)
    # FAT 变化的 ge20 子集（两年主样本且 total>=20）
    cr = s1["change_sensitivity"]["FAT_thr20"]
    common = sorted(g for g in countries if rows[(g, "2014")]["main_fat"] and rows[(g, "2024")]["main_fat"]
                    and rows[(g, "2014")]["total_fat"] >= 20 and rows[(g, "2024")]["total_fat"] >= 20)
    need(common == cr["countries"], "FAT change thr20 countries match")
    diffs = [rows[(g, "2024")]["src_mob_fat"] - rows[(g, "2014")]["src_mob_fat"] for g in common]
    need(med(diffs) == cr["median_change"], "FAT change thr20 median match")
    need(list(q1q3(diffs)) == cr["iqr"], "FAT change thr20 iqr match")

    # ---------------- 写出 ----------------
    cols = ["geo", "year", "has_data"]
    for tag in ("ge4", "fat"):
        cols += ["flag_b_" + tag, "flag_e_" + tag, "flag_b_pair"] if tag == "fat" else ["flag_b_" + tag, "flag_e_" + tag]
    cols = ["geo", "year", "has_data", "flag_b_ge4", "flag_e_ge4", "flag_b_fat", "flag_e_fat", "flag_b_pair"]
    for tag in ("ge4", "fat"):
        cols += ["total_" + tag, "sum3_" + tag, "nsp_" + tag, "resid_" + tag]
        cols += ["n_usu_" + tag, "n_mob_" + tag, "n_oth_" + tag]
        cols += ["nsp_share_" + tag, "cov_" + tag]
        cols += ["valid_" + tag, "main_" + tag, "nsp10_" + tag, "nsp05_" + tag]
        cols += ["src_usu_" + tag, "src_mob_" + tag, "src_oth_" + tag]
        cols += ["share_usu_" + tag, "share_mob_" + tag, "share_oth_" + tag]
    cols += ["main_pair", "nsp10_pair", "nsp05_pair", "fat_ge20", "fat_ge10",
             "main_fat_ge20", "main_fat_ge10"]

    for row in rows.values():
        row["has_data"] = 1 if (row["total_ge4"] is not None or row["total_fat"] is not None) else 0
        # main_pair / nsp[*]_pair 已在上面写入
    need(all(c in rows[(countries[0], years[0])] for c in cols), "all columns present")

    with PANEL.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for y in years:
            for g in countries:
                w.writerow(rows[(g, y)])
    # 回读 CSV 再核对关键中位数
    with PANEL.open(encoding="utf-8-sig") as f:
        rr = list(csv.DictReader(f))
    need(len(rr) == 341, "panel rows 341 (got %d)" % len(rr))
    rel = {(r["geo"], r["year"]): r for r in rr}
    for y in ["2014", "2024"]:
        for sev in SEVS:
            tag = SEV_TAG[sev]
            kept = [g for g in countries if rel[(g, y)]["main_" + tag] == "1"]
            v = med([float(rel[(g, y)]["src_mob_" + tag]) for g in kept])
            s1v = s1["specified_main"]["nsp_le_20"]["%s_%s" % (y, sev)]["mob_median"]
            need(abs(v - s1v) < 1e-9, "csv reload median %s %s %s == %s" % (y, sev, v, s1v))

    # ---------------- 样本计数表 ----------------
    counts_by_year = {}
    for y in years:
        ry = rows
        counts_by_year[y] = {
            "valid_ge4": sum(1 for g in countries if ry[(g, y)]["valid_ge4"]),
            "valid_fat": sum(1 for g in countries if ry[(g, y)]["valid_fat"]),
            "main_ge4": sum(1 for g in countries if ry[(g, y)]["main_ge4"]),
            "main_fat": sum(1 for g in countries if ry[(g, y)]["main_fat"]),
            "nsp10_ge4": sum(1 for g in countries if ry[(g, y)]["nsp10_ge4"]),
            "nsp10_fat": sum(1 for g in countries if ry[(g, y)]["nsp10_fat"]),
            "nsp05_ge4": sum(1 for g in countries if ry[(g, y)]["nsp05_ge4"]),
            "nsp05_fat": sum(1 for g in countries if ry[(g, y)]["nsp05_fat"]),
            "main_pair": sum(1 for g in countries if ry[(g, y)]["main_pair"]),
            "nsp10_pair": sum(1 for g in countries if ry[(g, y)]["nsp10_pair"]),
            "nsp05_pair": sum(1 for g in countries if ry[(g, y)]["nsp05_pair"]),
            "fat_ge20": sum(1 for g in countries if ry[(g, y)]["fat_ge20"]),
            "fat_ge10": sum(1 for g in countries if ry[(g, y)]["fat_ge10"]),
            "main_fat_ge20": sum(1 for g in countries if ry[(g, y)]["main_fat_ge20"]),
            "main_fat_ge10": sum(1 for g in countries if ry[(g, y)]["main_fat_ge10"]),
            "flag_b_ge4": sum(1 for g in countries if ry[(g, y)]["flag_b_ge4"]),
            "flag_b_fat": sum(1 for g in countries if ry[(g, y)]["flag_b_fat"]),
            "flag_b_pair": sum(1 for g in countries if ry[(g, y)]["flag_b_pair"]),
            "no_data": sum(1 for g in countries if ry[(g, y)]["has_data"] == 0),
        }

    # ---------------- 元数据 ----------------
    eu_agg = {}
    for (sev, w, g, y), v in recs.items():
        if g in geo_agg:
            eu_agg.setdefault(g, {}).setdefault(y, {}).setdefault(sev, {})[w] = v
    for g, yd in eu_agg.items():
        for y, sd in yd.items():
            for sev, dd in sd.items():
                tot = dd.get("TOTAL")
                spec_sum = sum((dd.get(c) or 0.0) for c in SPEC)
                if tot and tot > 0 and spec_sum > 0:
                    dd["_share_mob_spec"] = round((dd.get("OCC_MOB_JRNY") or 0.0) / spec_sum, 4)
                    dd["_share_usu_spec"] = round((dd.get("USU_IN") or 0.0) / spec_sum, 4)
                    dd["_share_oth_spec"] = round((dd.get("OTH") or 0.0) / spec_sum, 4)
                    dd["_nsp_share_total"] = round((dd.get("NSP") or 0.0) / tot, 4)
                    dd["_spec_sum"] = spec_sum

    label = raw.get("label")
    updated = raw.get("updated")
    wrk_labs = labs.get("wrkstat", {})
    meta = {
        "dataset": "hsw_ph3_01",
        "title": label,
        "api_updated": updated,
        "source_cache": str(CACHE),
        "dimensions": raw.get("id"),
        "dimension_sizes": dict(zip(raw.get("id", []), raw.get("size", []))),
        "wrkstat_labels": {c: wrk_labs.get(c, c) for c in ["TOTAL", "NSP", "USU_IN", "OCC_MOB_JRNY", "OTH"]},
        "wrkstat_main_denominator": SPEC,
        "severity_labels": {k: labs.get("severity", {}).get(k, k) for k in SEVS},
        "severity_codes": sorted(labs.get("severity", {}).keys()),
        "nace_r2_values_in_cache": list(raw["dimension"]["nace_r2"]["category"]["label"].keys()),
        "sex_values_in_cache": list(raw["dimension"]["sex"]["category"]["label"].keys()),
        "age_values_in_cache": list(raw["dimension"]["age"]["category"]["label"].keys()),
        "unit_values_in_cache": list(raw["dimension"]["unit"]["category"]["label"].keys()),
        "countries": countries,
        "eu_aggregates": geo_agg,
        "years": years,
        "flag_codes": dict(Counter(status.values())),
        "flag_definitions": {"b": "break in time series", "e": "estimated"},
        "panel_rows": 341,
        "panel_columns": cols,
        "counts_by_year": counts_by_year,
        "eu_aggregates_detail": eu_agg,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    out = {
        "dataset": "hsw_ph3_01",
        "stage": "stage2_build",
        "checks_total": chk["total"],
        "checks_failed": chk["failed"],
        "checks": chk["items"],
        "panel_file": PANEL.name,
        "panel_rows": 341,
        "panel_columns": len(cols),
        "counts_by_year": counts_by_year,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("PANEL rows=341 cols=%d" % len(cols))
    print("CHECKS total=%d failed=%d" % (chk["total"], chk["failed"]))
    if chk["failed"]:
        for it in chk["items"]:
            if not it["ok"]:
                print("FAIL:", it["msg"])
    print("WROTE", META.name, OUT.name)
    assert chk["failed"] == 0


if __name__ == "__main__":
    main()
