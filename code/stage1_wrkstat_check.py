# -*- coding: utf-8 -*-
"""round-011 候选 1（Eurostat ESAW 工位类型构成与严重度梯度 hsw_ph3_01）阶段 1 数据核查。

只读取数（Eurostat API，缓存 _cache/hsw_ph3_01_NR_all.json）：
unit=NR, sex=T, age=TOTAL, nace_r2=TOTAL, severity=D_GE4 与 FAT, time=2014..2024。
输出 stage1_wrkstat_check.json，不改任何稿件、台账或锁。
"""
import json
import urllib.request
import urllib.parse
import statistics as st
import collections
import time as _time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
CACHE.mkdir(exist_ok=True)
OUT = HERE / "stage1_wrkstat_check.json"

CATS = ["USU_IN", "OCC_MOB_JRNY", "OTH", "NSP"]
SEVS = ["D_GE4", "FAT"]
YEARS = [str(y) for y in range(2014, 2025)]
GEO_OK = lambda g: len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")


def fetch(ds, params, tag):
    fp = CACHE / (tag + ".json")
    if fp.exists():
        return json.loads(fp.read_text(encoding="utf-8"))
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=180) as r:
                d = json.load(r)
            fp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            return d
        except Exception as e:  # noqa: BLE001
            last = e
            _time.sleep(3 * (attempt + 1))
    raise last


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
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        recs[(rec["severity"], rec["wrkstat"], rec["geo"], rec["time"])] = float(v)
    status = {}
    for k, sflag in d.get("status", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        status[(rec["severity"], rec["wrkstat"], rec["geo"], rec["time"])] = sflag
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def med(vals):
    vals = [x for x in vals if x is not None]
    return round(st.median(vals), 4) if vals else None


def q1q3(vals):
    vals = sorted(x for x in vals if x is not None)
    if len(vals) < 4:
        return None, None
    n = len(vals)
    lo = vals[: n // 2] if n % 2 == 0 else vals[: n // 2]
    hi = vals[(n + 1) // 2:]
    return round(st.median(lo), 4), round(st.median(hi), 4)


def main():
    d = fetch("hsw_ph3_01", {
        "unit": "NR", "sex": "T", "age": "TOTAL", "nace_r2": "TOTAL",
        "severity": SEVS, "time": YEARS}, "hsw_ph3_01_NR_all")
    recs, status, labs = unpack(d)
    wrk_labs = labs.get("wrkstat", {})
    geo_labs = labs.get("geo", {})
    times = sorted(labs.get("time", {}).keys())

    out = {
        "dataset": "hsw_ph3_01",
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "years_in_response": times,
        "wrkstat_labels": {c: wrk_labs.get(c, c) for c in ["TOTAL"] + CATS},
        "severity_codes": sorted(labs.get("severity", {}).keys()),
        "geo_codes": sorted(g for g in geo_labs if GEO_OK(g)),
        "status_flag_counts": dict(collections.Counter(status.values())),
    }

    # index[sev][year][geo][cat] and status
    idx = collections.defaultdict(lambda: collections.defaultdict(dict))
    status_idx = collections.defaultdict(lambda: collections.defaultdict(dict))
    for (sev, w, g, y), v in recs.items():
        if not GEO_OK(g):
            continue
        idx[sev][y].setdefault(g, {})[w] = v
        stf = status.get((sev, w, g, y), "")
        if stf:
            status_idx[sev][y][(g, w)] = stf
    # status could also exist for cells absent from value? include all status keys per geo/year
    status_gy = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(list)))
    status_only = []
    for (sev, w, g, y), sflag in status.items():
        if not GEO_OK(g):
            continue
        status_gy[sev][y][g].append(sflag)
        if (sev, w, g, y) not in recs:
            status_only.append({"sev": sev, "wrkstat": w, "geo": g, "year": y, "flag": sflag})

    def shares_for(sev, y):
        """returns dicts: share (4-cat denominator), nsp_share (NSP/TOTAL), coverage (4cat/TOTAL),
        total, zero_mob countries, counts for mob"""
        sh, nsp, cov, tot = {}, {}, {}, {}
        for g, dd in idx.get(sev, {}).get(y, {}).items():
            cats = {c: dd.get(c) for c in CATS}
            # treat missing as None; only compute if all four present or treat missing as 0? Keep explicit presence
            present = [c for c in CATS if cats[c] is not None]
            ssum = sum(cats[c] for c in CATS if cats[c] is not None)
            T = dd.get("TOTAL")
            if ssum <= 0 or T is None or T <= 0:
                continue
            sh[g] = {c: (cats[c] if cats[c] is not None else 0.0) / ssum for c in CATS}
            nsp[g] = round((cats["NSP"] or 0.0) / T, 4)
            cov[g] = round(ssum / T, 4)
            tot[g] = T
        return sh, nsp, cov, tot

    out["by_year"] = {}
    for y in YEARS:
        yrec = {}
        for sev in SEVS:
            if y not in idx.get(sev, {}):
                yrec[sev] = {"n_countries": 0}
                continue
            sh, nsp, cov, tot = shares_for(sev, y)
            med_by = {c: med([sh[g][c] for g in sh]) for c in CATS}
            zero_mob = sorted([g for g in sh if sh[g]["OCC_MOB_JRNY"] == 0])
            zero_in = sorted([g for g in sh if sh[g]["USU_IN"] == 0])
            flag_gy = {g: sorted(set(fls)) for g, fls in status_gy[sev][y].items() if fls}
            yrec[sev] = {
                "n_countries": len(sh),
                "countries": sorted(sh),
                "medians": med_by,
                "mob_mean_simple": round(sum(sh[g]["OCC_MOB_JRNY"] for g in sh) / len(sh), 4) if sh else None,
                "mob_iqr": q1q3([sh[g]["OCC_MOB_JRNY"] for g in sh]),
                "mob_zero_countries": zero_mob,
                "mob_zero_count": len(zero_mob),
                "nsp_share_median": med(list(nsp.values())),
                "nsp_share_max": max(nsp.values()) if nsp else None,
                "nsp_gt20_countries": sorted([g for g in nsp if nsp[g] > 0.20]),
                "coverage_median": med(list(cov.values())),
                "coverage_min": min(cov.values()) if cov else None,
                "coverage_lt80_countries": sorted([g for g in cov if cov[g] < 0.80]),
                "total_median": med(list(tot.values())),
                "total_min": min(tot.values()) if tot else None,
                "total_max": max(tot.values()) if tot else None,
                "total_lt10_countries": sorted([g for g, v in tot.items() if v < 10]),
                "total_lt20_countries": sorted([g for g, v in tot.items() if v < 20]),
                "flag_gy": flag_gy,
                "flag_b_country_years": sum(1 for fls in status_gy[sev][y].values() if "b" in fls),
            }
        out["by_year"][y] = yrec

    # zero-value diagnostics for 2024 and 2014 (is OCC_MOB_JRNY really 0 / present?)
    out["zero_diag"] = {}
    for y in ["2014", "2024"]:
        z = {}
        for sev in SEVS:
            z[sev] = {}
            for g, dd in idx.get(sev, {}).get(y, {}).items():
                mob = dd.get("OCC_MOB_JRNY")
                tot = dd.get("TOTAL")
                z[sev][g] = {"mob_present": "OCC_MOB_JRNY" in dd, "mob_value": mob,
                             "mob_flag": status.get((sev, "OCC_MOB_JRNY", g, y), ""),
                             "total_present": "TOTAL" in dd, "total_value": tot,
                             "total_flag": status.get((sev, "TOTAL", g, y), "")}
        out["zero_diag"][y] = z

    # paired FAT - D_GE4 same country-year
    out["paired"] = {}
    for y in ["2014", "2024"]:
        shD, _, _, _ = shares_for("D_GE4", y)
        shF, _, _, _ = shares_for("FAT", y)
        common = sorted(set(shD) & set(shF))
        by_c = {}
        for c in CATS:
            diffs = [shF[g][c] - shD[g][c] for g in common]
            by_c[c] = {"median_diff": med(diffs), "iqr": q1q3(diffs),
                       "n_pos": sum(1 for x in diffs if x > 0),
                       "n_neg": sum(1 for x in diffs if x < 0),
                       "n_zero": sum(1 for x in diffs if x == 0), "n": len(diffs)}
        out["paired"][y] = {"n_pairs": len(common), "countries": common, "by_cat": by_c,
                            "per_country_mob_diff": {g: round(shF[g]["OCC_MOB_JRNY"] - shD[g]["OCC_MOB_JRNY"], 4) for g in common}}

    # 2014 -> 2024 same-country paired change (countries with valid share in both years)
    out["change_14_24"] = {}
    for sev in SEVS:
        s14, _, _, _ = shares_for(sev, "2014")
        s24, _, _, _ = shares_for(sev, "2024")
        common = sorted(set(s14) & set(s24))
        by_c = {}
        for c in CATS:
            diffs = [s24[g][c] - s14[g][c] for g in common]
            by_c[c] = {"median_change": med(diffs), "iqr": q1q3(diffs),
                       "n_up": sum(1 for x in diffs if x > 0),
                       "n_down": sum(1 for x in diffs if x < 0),
                       "n_up_down_14": sum(1 for g in common if s14[g][c] < s24[g][c]),
                       "n": len(diffs), "countries": common}
        out["change_14_24"][sev] = {"n_countries": len(common), "by_cat": by_c,
                                    "per_country_mob_2014": {g: round(s14[g]["OCC_MOB_JRNY"], 4) for g in common},
                                    "per_country_mob_2024": {g: round(s24[g]["OCC_MOB_JRNY"], 4) for g in common},
                                    "countries_only_2014": sorted(set(s14) - set(s24)),
                                    "countries_only_2024": sorted(set(s24) - set(s14))}

    # 2024 descriptive extreme countries
    for sev in SEVS:
        sh, _, _, _ = shares_for(sev, "2024")
        ranked = sorted(sh.items(), key=lambda kv: kv[1]["OCC_MOB_JRNY"], reverse=True)
        out.setdefault("mob_2024_list", {})[sev] = [
            {"geo": g, "mob_share": round(v["OCC_MOB_JRNY"], 4),
             "usu_in": round(v["USU_IN"], 4), "oth": round(v["OTH"], 4), "nsp": round(v["NSP"], 4)}
            for g, v in ranked]
    for sev in SEVS:
        sh, _, _, _ = shares_for(sev, "2014")
        ranked = sorted(sh.items(), key=lambda kv: kv[1]["OCC_MOB_JRNY"], reverse=True)
        out.setdefault("mob_2014_list", {})[sev] = [
            {"geo": g, "mob_share": round(v["OCC_MOB_JRNY"], 4)} for g, v in ranked]

    # ---------- 主口径：分母为三个已指明类别（USU_IN + OCC_MOB_JRNY + OTH），按 NSP/TOTAL 门槛筛报告国家
    SPEC = ["USU_IN", "OCC_MOB_JRNY", "OTH"]

    def spec_shares(sev, y):
        sh, nsp, tot = {}, {}, {}
        for g, dd in idx.get(sev, {}).get(y, {}).items():
            T = dd.get("TOTAL")
            if T is None or T <= 0:
                continue
            cats = {c: (dd.get(c) or 0.0) for c in SPEC}
            ssum = sum(cats.values())
            if ssum <= 0:
                continue
            nsp[g] = round((dd.get("NSP") or 0.0) / T, 4)
            tot[g] = T
            sh[g] = {c: cats[c] / ssum for c in SPEC}
            sh[g]["NSP_share_of_total"] = nsp[g]
        return sh, nsp, tot

    out["specified_main"] = {}
    for nsp_thr in [0.20, 0.10, 0.05]:
        thr_key = "nsp_le_%02d" % int(round(nsp_thr * 100))
        rec = {"nsp_threshold": nsp_thr}
        for y in ["2014", "2024"]:
            for sev in SEVS:
                sh, nsp, tot = spec_shares(sev, y)
                keep = [g for g in sh if nsp[g] <= nsp_thr]
                excl = sorted(g for g in sh if nsp[g] > nsp_thr)
                vals_mob = [sh[g]["OCC_MOB_JRNY"] for g in keep]
                vals_usu = [sh[g]["USU_IN"] for g in keep]
                vals_oth = [sh[g]["OTH"] for g in keep]
                geo_year = set(idx.get(sev, {}).get(y, {}).keys())
                rec["%s_%s" % (y, sev)] = {
                    "n": len(keep), "countries": sorted(keep), "excluded_nsp": excl,
                    "n_nonreporting": len(geo_year - set(sh)),
                    "nonreporting_or_zero_spec": sorted(geo_year - set(sh)),
                    "mob_median": med(vals_mob), "mob_iqr": q1q3(vals_mob),
                    "usu_median": med(vals_usu), "oth_median": med(vals_oth),
                    "mob_zero_reporting_countries": sorted(g for g in keep if sh[g]["OCC_MOB_JRNY"] == 0),
                    "total_median": med([tot[g] for g in keep]),
                    "total_lt20": sorted(g for g in keep if tot[g] < 20),
                    "total_lt10": sorted(g for g in keep if tot[g] < 10),
                    "totals": {g: tot[g] for g in keep},
                    "mob_share": {g: round(sh[g]["OCC_MOB_JRNY"], 4) for g in keep},
                }
        # paired and change under this threshold
        for y in ["2014", "2024"]:
            shD, nspD, _ = spec_shares("D_GE4", y)
            shF, nspF, _ = spec_shares("FAT", y)
            common = sorted(g for g in set(shD) & set(shF) if nspD[g] <= nsp_thr and nspF[g] <= nsp_thr)
            diffs_mob = [shF[g]["OCC_MOB_JRNY"] - shD[g]["OCC_MOB_JRNY"] for g in common]
            rec["paired_%s" % y] = {
                "n_pairs": len(common), "countries": common,
                "mob_median_diff": med(diffs_mob), "mob_iqr": q1q3(diffs_mob),
                "mob_n_pos": sum(1 for x in diffs_mob if x > 0),
                "mob_n_neg": sum(1 for x in diffs_mob if x < 0),
                "mob_n_zero": sum(1 for x in diffs_mob if x == 0),
                "per_country": {g: round(shF[g]["OCC_MOB_JRNY"] - shD[g]["OCC_MOB_JRNY"], 4) for g in common},
            }
        for sev in SEVS:
            s14, nsp14, _ = spec_shares(sev, "2014")
            s24, nsp24, _ = spec_shares(sev, "2024")
            common = sorted(g for g in set(s14) & set(s24) if nsp14[g] <= nsp_thr and nsp24[g] <= nsp_thr)
            rec["change_%s" % sev] = {
                "n_countries": len(common), "countries": common,
                "countries_2014_only_valid": sorted(g for g in set(s14) - set(s24) if nsp14[g] <= nsp_thr),
                "countries_2024_only_valid": sorted(g for g in set(s24) - set(s14) if nsp24[g] <= nsp_thr),
                "mob_change_median": med([s24[g]["OCC_MOB_JRNY"] - s14[g]["OCC_MOB_JRNY"] for g in common]),
                "mob_change_iqr": q1q3([s24[g]["OCC_MOB_JRNY"] - s14[g]["OCC_MOB_JRNY"] for g in common]),
                "mob_n_up": sum(1 for g in common if s24[g]["OCC_MOB_JRNY"] > s14[g]["OCC_MOB_JRNY"]),
                "mob_n_down": sum(1 for g in common if s24[g]["OCC_MOB_JRNY"] < s14[g]["OCC_MOB_JRNY"]),
                "by_cat": {c: {"median_change": med([s24[g][c] - s14[g][c] for g in common]),
                               "n_up": sum(1 for g in common if s24[g][c] > s14[g][c]),
                               "n_down": sum(1 for g in common if s24[g][c] < s14[g][c]),
                               "iqr": q1q3([s24[g][c] - s14[g][c] for g in common])} for c in SPEC},
                "per_country_mob_2014": {g: round(s14[g]["OCC_MOB_JRNY"], 4) for g in common},
                "per_country_mob_2024": {g: round(s24[g]["OCC_MOB_JRNY"], 4) for g in common},
                "per_country_nsp_2014": {g: nsp14[g] for g in common},
                "per_country_nsp_2024": {g: nsp24[g] for g in common},
            }
        out["specified_main"][thr_key] = rec

    # 报告国家逐年的 NSP 与 mob 中位（主口径 NSP<=20%）
    out["yearly_main_nsp20"] = {}
    for y in YEARS:
        yy = {}
        for sev in SEVS:
            sh, nsp, tot = spec_shares(sev, y)
            keep = [g for g in sh if nsp[g] <= 0.20]
            excl = sorted(g for g in sh if nsp[g] > 0.20)
            yy[sev] = {"n": len(keep), "excluded_nsp_gt20": excl,
                       "mob_median": med([sh[g]["OCC_MOB_JRNY"] for g in keep]),
                       "mob_iqr": q1q3([sh[g]["OCC_MOB_JRNY"] for g in keep]),
                       "usu_median": med([sh[g]["USU_IN"] for g in keep]),
                       "nsp_median_all": med(list(nsp.values()))}
        out["yearly_main_nsp20"][y] = yy

    # EU 汇总代码（EU27_2020 / EU27_2007 / EU28）口径
    out["eu_aggregates"] = {}
    for (sev, w, g, y), v in recs.items():
        if g in ("EU27_2020", "EU27_2007", "EU28"):
            out["eu_aggregates"].setdefault(g, {}).setdefault(y, {}).setdefault(sev, {})[w] = v
    for g, yd in out["eu_aggregates"].items():
        for y, sd in yd.items():
            for sev, dd in sd.items():
                tot = dd.get("TOTAL")
                spec = sum(dd.get(c, 0.0) or 0.0 for c in SPEC)
                if tot and tot > 0 and spec > 0:
                    dd["_share_mob_spec"] = round((dd.get("OCC_MOB_JRNY") or 0.0) / spec, 4)
                    dd["_share_usu_spec"] = round((dd.get("USU_IN") or 0.0) / spec, 4)
                    dd["_nsp_share_total"] = round((dd.get("NSP") or 0.0) / tot, 4)
                    dd["_spec_sum"] = spec

    # 敏感性：FAT 计数门槛（FAT TOTAL >= 20）、剔除报告扩展国
    sens = {}
    for y in ["2014", "2024"]:
        for thr in [10, 20]:
            shD, nspD, totD = spec_shares("D_GE4", y)
            shF, nspF, totF = spec_shares("FAT", y)
            keepF = [g for g in shF if nspF[g] <= 0.20 and totF[g] >= thr]
            keepD = [g for g in shD if nspD[g] <= 0.20]
            common = sorted(g for g in set(keepD) & set(keepF) if nspD[g] <= 0.20 and nspF[g] <= 0.20)
            diffs = [shF[g]["OCC_MOB_JRNY"] - shD[g]["OCC_MOB_JRNY"] for g in common]
            sens["%s_fat_ge%d" % (y, thr)] = {
                "fat_n": len(keepF), "fat_mob_median": med([shF[g]["OCC_MOB_JRNY"] for g in keepF]),
                "fat_mob_iqr": q1q3([shF[g]["OCC_MOB_JRNY"] for g in keepF]),
                "paired_n": len(common), "paired_mob_median_diff": med(diffs),
                "paired_n_pos": sum(1 for x in diffs if x > 0), "paired_n_neg": sum(1 for x in diffs if x < 0),
            }
    out["sensitivity_fat_count"] = sens

    # 2014->2024 变化：两年度 FAT 均 >= 20 的共同国家（稳健子集）
    for sev_main, thr in [("FAT", 20), ("D_GE4", 0)]:
        s14, nsp14, tot14 = spec_shares("FAT", "2014") if sev_main == "FAT" else spec_shares("D_GE4", "2014")
        s24, nsp24, tot24 = spec_shares("FAT", "2024") if sev_main == "FAT" else spec_shares("D_GE4", "2024")
        common = sorted(g for g in set(s14) & set(s24)
                        if nsp14[g] <= 0.20 and nsp24[g] <= 0.20 and tot14[g] >= thr and tot24[g] >= thr)
        diffs = [s24[g]["OCC_MOB_JRNY"] - s14[g]["OCC_MOB_JRNY"] for g in common]
        out.setdefault("change_sensitivity", {})[sev_main + "_thr%d" % thr] = {
            "n": len(common), "countries": common,
            "median_change": med(diffs), "iqr": q1q3(diffs),
            "n_up": sum(1 for x in diffs if x > 0), "n_down": sum(1 for x in diffs if x < 0)}
    # 2014->2024 变化：剔除新报告国（DE、IS、IT）不影响，因共同样本只取两年都有效者
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("WROTE", OUT)
    print("updated:", out["updated"], "n_geos:", len(out["geo_codes"]))
    for y in ["2014", "2024"]:
        for sev in SEVS:
            r = out["by_year"][y][sev]
            print(y, sev, "n=", r["n_countries"], "median mob=", r["medians"]["OCC_MOB_JRNY"],
                  "zero_mob=", r["mob_zero_countries"], "cov_med=", r["coverage_median"],
                  "nsp_med=", r["nsp_share_median"], "flag_b=", r["flag_b_country_years"],
                  "tot_lt20=", r["total_lt20_countries"])
    for y in ["2014", "2024"]:
        print("paired", y, out["paired"][y]["n_pairs"], {k: v["median_diff"] for k, v in out["paired"][y]["by_cat"].items()})
    for sev in SEVS:
        print("change", sev, out["change_14_24"][sev]["n_countries"],
              {k: v["median_change"] for k, v in out["change_14_24"][sev]["by_cat"].items()})
    m = out["specified_main"]["nsp_le_20"]
    print("=== MAIN nsp<=20 ===")
    for y in ["2014", "2024"]:
        for sev in SEVS:
            r = m["%s_%s" % (y, sev)]
            print(y, sev, "n=", r["n"], "mob_med=", r["mob_median"], "iqr=", r["mob_iqr"],
                  "zero_rep=", r["mob_zero_reporting_countries"], "lt20=", r["total_lt20"],
                  "excl=", r["excluded_nsp"])
        print("paired", y, m["paired_%s" % y]["n_pairs"], m["paired_%s" % y]["mob_median_diff"],
              "pos", m["paired_%s" % y]["mob_n_pos"], "neg", m["paired_%s" % y]["mob_n_neg"],
              "zero", m["paired_%s" % y]["mob_n_zero"])
    for sev in SEVS:
        r = m["change_%s" % sev]
        print("change", sev, "n=", r["n_countries"], "med=", r["mob_change_median"], "iqr=", r["mob_change_iqr"],
              "up", r["mob_n_up"], "down", r["mob_n_down"])
    print("yearly n and median mob (nsp<=20):")
    for y in YEARS:
        print(y, {sev: (out["yearly_main_nsp20"][y][sev]["n"], out["yearly_main_nsp20"][y][sev]["mob_median"]) for sev in SEVS})


if __name__ == "__main__":
    main()
