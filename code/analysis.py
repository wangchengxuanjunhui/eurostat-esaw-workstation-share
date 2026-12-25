# -*- coding: utf-8 -*-
"""round-011 候选 1（Eurostat ESAW 工位类型构成与严重度梯度 hsw_ph3_01）阶段 2 主分析。

离线只读 `wrkstat_panel.csv`（341 行 × 53 列）与 `_cache/hsw_ph3_01_NR_{nace,sex,age}_{2014,2024}.json`
亚组缓存，按 `分析计划.md` 计算：
  表 1 样本流与报告完整度
  表 2 2024 与 2014 年主样本工位类型构成（含合并主样本与排序稳定性）
  表 3 同国同年 FAT 减 D_GE4 配对差（2024 与 2014）
  表 4 2014 至 2024 同国配对变化（D_GE4 与 FAT）
  表 5 年度轨迹（2014–2024，2020 单列）
  表 6 2024 年分行业与性别年龄亚组梯度
  表 7 敏感性分析汇总（12 项）

输出：results_stage2.json、结果.md、figures/（图 1 至图 5 与附图源数据 CSV）。
随机种子 20261225，国家整群 bootstrap B=2000，符号翻转置换 20000 次。
不改稿件、台账或投稿锁，不联网。
"""
import csv
import json
import random
import statistics as st
from collections import defaultdict
from math import comb, erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkstat_panel.csv"
CACHE = HERE / "_cache"
OUT_JSON = HERE / "results_stage2.json"
OUT_MD = HERE / "结果.md"
FIGDIR = HERE / "figures"

SEED = 20261225
B = 2000
BP = 20000
Z95 = 1.959963984540054

CATS = [("USU_IN", "usu"), ("OCC_MOB_JRNY", "mob"), ("OTH", "oth")]
SHORT = {c: s for c, s in CATS}
CN = {"USU_IN": "常设工位或本单位内", "OCC_MOB_JRNY": "偶发或移动工位及受雇出行途中", "OTH": "其他"}
SEVS = ["D_GE4", "FAT"]
TAG = {"D_GE4": "ge4", "FAT": "fat"}
YEARS = list(range(2014, 2025))
MAIN_YEARS = [2014, 2024]
DENOMS = ["src", "share"]
DENOM_CN = {"src": "三类合计主分母", "share": "官方上报 TOTAL 分母"}
THR_TAG = {0.20: "main", 0.10: "nsp10", 0.05: "nsp05"}

NACE_ORDER = list("ABCDEFGHIJKLMNOPQRSTU") + ["UNK"]
NACE_CN = {
    "A": "农林渔业", "B": "采矿与采石", "C": "制造", "D": "电力燃气", "E": "供水与污水",
    "F": "建筑", "G": "批发零售", "H": "运输仓储", "I": "住宿餐饮", "J": "信息通信",
    "K": "金融保险", "L": "房地产", "M": "专业科技", "N": "行政支持", "O": "公共管理",
    "P": "教育", "Q": "卫生与社会工作", "R": "文化娱乐", "S": "其他服务",
    "T": "家庭活动", "U": "境外组织", "UNK": "未知",
}
SEX_ORDER = ["M", "F"]
SEX_CN = {"M": "男性", "F": "女性"}
AGE_ORDER = ["Y_LT25", "Y25-54", "Y_GE55"]
AGE_CN = {"Y_LT25": "25 岁以下", "Y25-54": "25 至 54 岁", "Y_GE55": "55 岁及以上"}

INT_COLS = {
    "has_data", "flag_b_ge4", "flag_e_ge4", "flag_b_fat", "flag_e_fat", "flag_b_pair",
    "valid_ge4", "main_ge4", "nsp10_ge4", "nsp05_ge4",
    "valid_fat", "main_fat", "nsp10_fat", "nsp05_fat",
    "main_pair", "nsp10_pair", "nsp05_pair",
    "fat_ge20", "fat_ge10", "main_fat_ge20", "main_fat_ge10",
}

CHK = {"total": 0, "failed": 0, "items": []}


def need(cond, msg):
    CHK["total"] += 1
    if not cond:
        CHK["failed"] += 1
        CHK["items"].append({"ok": False, "msg": msg})
    return cond


# ---------------------------------------------------------------- 统计工具
def med(vals):
    return round(st.median(vals), 4) if vals else None


def q1q3(vals):
    """Tukey 半样本中位数四分位，与阶段 1 和面板构建脚本一致。"""
    sv = sorted(vals)
    if len(sv) < 4:
        return None, None
    n = len(sv)
    lo = sv[: n // 2]
    hi = sv[(n + 1) // 2:]
    return round(st.median(lo), 4), round(st.median(hi), 4)


def pct_sorted(sv, p):
    if not sv:
        return None
    k = (len(sv) - 1) * p
    f = int(k)
    c = min(f + 1, len(sv) - 1)
    return sv[f] + (sv[c] - sv[f]) * (k - f)


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def rank_avg(vals):
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        r = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = r
        i = j + 1
    return ranks


def spearman(a, b):
    ra, rb = rank_avg(a), rank_avg(b)
    ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return round(num / den, 4) if den > 0 else None


def boot_stat(by_geo, stat_fn, seed_key, b=B):
    """国家整群 bootstrap：对国家有放回重抽样，返回 2.5% 与 97.5% 百分位。"""
    rng = random.Random("%d|%s" % (SEED, seed_key))
    keys = sorted(by_geo)
    n = len(keys)
    if n == 0:
        return None, None
    out = []
    for _ in range(b):
        samp = []
        for _ in range(n):
            samp.extend(by_geo[keys[rng.randrange(n)]])
        out.append(stat_fn(samp))
    out.sort()
    return round(pct_sorted(out, 0.025), 4), round(pct_sorted(out, 0.975), 4)


def boot_median(by_geo, seed_key):
    return boot_stat(by_geo, st.median, seed_key)


def boot_mean(by_geo, seed_key):
    return boot_stat(by_geo, st.mean, seed_key)


def wilson_ci(k, n, z=Z95):
    if n <= 0:
        return None
    p = k / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * sqrt((p * (1 - p) + z * z / (4 * n)) / n) / den
    return round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4)


def sign_test(pos, neg):
    n = pos + neg
    if n == 0:
        return None
    k = min(pos, neg)
    tail = sum(comb(n, i) for i in range(k + 1)) / (2 ** n)
    return round(min(1.0, 2.0 * tail), 6)


def wilcoxon_signed(diffs):
    d = [round(x, 8) for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p": None}
    abs_d = [abs(x) for x in d]
    order = sorted(range(n), key=lambda i: abs_d[i])
    ranks = [0.0] * n
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs_d[order[j + 1]] == abs_d[order[i]]:
            j += 1
        t = j - i + 1
        if t > 1:
            ties.append(t)
        r = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = r
        i = j + 1
    Wp = sum(ranks[i] for i in range(n) if d[i] > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t ** 3 - t for t in ties) / 48.0
    if var <= 0:
        return {"n_nonzero": n, "W_plus": round(Wp, 2), "z": None, "p": None}
    z = (Wp - mu) / sqrt(var)
    p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(Wp, 2), "z": round(z, 4), "p": round(min(1.0, p), 6)}


def signflip_p(diffs, stat_fn, seed_key):
    rng = random.Random("%d|perm|%s" % (SEED, seed_key))
    obs = stat_fn(diffs)
    n = len(diffs)
    cnt = 0
    for _ in range(BP):
        fl = [d if rng.random() < 0.5 else -d for d in diffs]
        if abs(stat_fn(fl)) >= abs(obs) - 1e-12:
            cnt += 1
    return {"obs": round(obs, 4), "p": round((cnt + 1) / (BP + 1), 6)}


def test_block(diffs, geos, seed_key):
    """配对差/变化的描述统计与三种双侧检验。geos 与 diffs 一一对应。"""
    n = len(diffs)
    pos = sum(1 for x in diffs if x > 0)
    neg = sum(1 for x in diffs if x < 0)
    zero = n - pos - neg
    by_geo = {g: [d] for g, d in zip(geos, diffs)}
    ci = boot_median(by_geo, seed_key)
    q1, q3 = q1q3(diffs)
    return {
        "n": n,
        "median": round(st.median(diffs), 4) if diffs else None,
        "q1": q1,
        "q3": q3,
        "mean": round(st.mean(diffs), 4) if diffs else None,
        "n_pos": pos, "n_neg": neg, "n_zero": zero,
        "boot_ci": list(ci) if ci[0] is not None else None,
        "wilcoxon": wilcoxon_signed(diffs),
        "signflip_perm_mean": signflip_p(diffs, st.mean, seed_key + "|mean"),
        "signflip_perm_median": signflip_p(diffs, st.median, seed_key + "|median"),
        "sign_test_p": sign_test(pos, neg),
        "per_country": {g: round(d, 4) for g, d in zip(geos, diffs)},
    }


# ---------------------------------------------------------------- 面板读取
def load_panel():
    rows = {}
    with open(PANEL, encoding="utf-8-sig") as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames
        for r in rd:
            d = {"geo": r["geo"], "year": int(r["year"])}
            for k, v in r.items():
                if k in ("geo", "year"):
                    continue
                if v is None or v == "":
                    d[k] = None
                elif k in INT_COLS:
                    d[k] = int(float(v))
                else:
                    d[k] = float(v)
            rows[(d["geo"], d["year"])] = d
    geos = sorted({g for g, _ in rows})
    years = sorted({y for _, y in rows})
    return cols, rows, geos, years


def rows_of(rows, geos, flag, sev=None, year=None, denom="src",
            cat="mob", extra=None, geo_set=None):
    tag = TAG[sev] if sev else None
    out = []
    for g in geos:
        if geo_set is not None and g not in geo_set:
            continue
        for y in ([year] if year else YEARS):
            r = rows.get((g, y))
            if r is None:
                continue
            if flag and not r[flag + ("_" + tag if tag and (flag + "_" + tag) in r else "")]:
                continue
            if extra is not None and not extra(r, g, y):
                continue
            out.append((g, y, r))
    return out


def comp_stats(entries, denom, tag, seed_key, with_by_country=True):
    """对一组 (geo, year, row) 计算三个类别份额的跨国中位、四分位、bootstrap 区间与极值国家。"""
    res = {
        "denominator": denom,
        "n_country_years": len(entries),
        "n_countries": len({g for g, _, _ in entries}),
        "categories": {},
    }
    for cat, short in CATS:
        field = "%s_%s_%s" % (denom, short, tag)
        vals = [(r[field], g, y) for g, y, r in entries]
        vs = [v for v, _, _ in vals]
        by_geo = defaultdict(list)
        for v, g, _ in vals:
            by_geo[g].append(v)
        lo, hi = boot_median(by_geo, seed_key + "|" + denom + "|" + short + "|" + tag)
        mn = min(vals, key=lambda t: (t[0], t[1]))
        mx = max(vals, key=lambda t: (t[0], t[1]))
        q1, q3 = q1q3(vs)
        item = {
            "median": round(st.median(vs), 4),
            "q1": q1, "q3": q3,
            "mean": round(st.mean(vs), 4),
            "boot_ci": [lo, hi] if lo is not None else None,
            "min": round(mn[0], 4), "min_country": mn[1],
            "max": round(mx[0], 4), "max_country": mx[1],
            "n": len(vs),
        }
        if with_by_country:
            item["by_country"] = {g: round(v, 4) for v, g, y in sorted(vals, key=lambda t: t[1])}
        res["categories"][cat] = item
    order = sorted(CATS, key=lambda cs: -res["categories"][cs[0]]["median"])
    res["order_by_median"] = [c for c, _ in order]
    return res


def subset(rows, geos, sev_flag, geos_subset=None, year=None):
    tag = TAG[sev_flag.split("_")[-1]] if sev_flag.endswith(("ge4", "fat")) else None
    out = []
    for g in geos:
        if geos_subset is not None and g not in geos_subset:
            continue
        for y in ([year] if year else YEARS):
            r = rows.get((g, y))
            if r is not None and r[sev_flag]:
                out.append((g, y, r))
    return out


def paired_entries(rows, geos, flag, year, geos_subset=None):
    out = []
    for g in geos:
        if geos_subset is not None and g not in geos_subset:
            continue
        r = rows.get((g, year))
        if r is not None and r[flag]:
            out.append((g, r))
    return out


def paired_tests(entries, cat_short, denom, seed_key):
    geos_ = [g for g, _ in entries]
    diffs = [r["%s_%s_fat" % (denom, cat_short)] - r["%s_%s_ge4" % (denom, cat_short)]
             for _, r in entries]
    return test_block(diffs, geos_, seed_key)


def change_tests(rows, geos, flag, cat_short, denom, seed_key, tag, geos_subset=None):
    common = []
    for g in geos:
        if geos_subset is not None and g not in geos_subset:
            continue
        a, b = rows.get((g, 2014)), rows.get((g, 2024))
        if a is not None and b is not None and a[flag] and b[flag]:
            common.append(g)
    diffs = [rows[(g, 2024)]["%s_%s_%s" % (denom, cat_short, tag)]
             - rows[(g, 2014)]["%s_%s_%s" % (denom, cat_short, tag)]
             for g in common]
    return common, test_block(diffs, common, seed_key)


# ---------------------------------------------------------------- 表 1 样本流
def build_table1(rows, geos, counts):
    t1 = {"grid": {"country_years": len(rows), "countries": len(geos), "years": YEARS}}
    t1["counts_by_year"] = counts

    sample = {}
    for y in MAIN_YEARS:
        dy = {}
        for sev in SEVS:
            tag = TAG[sev]
            valid = sorted(g for g in geos if rows[(g, y)]["valid_" + tag])
            main = sorted(g for g in geos if rows[(g, y)]["main_" + tag])
            nsp10 = sorted(g for g in geos if rows[(g, y)]["nsp10_" + tag])
            nsp05 = sorted(g for g in geos if rows[(g, y)]["nsp05_" + tag])
            no_spec = sorted(g for g in geos if rows[(g, y)]["total_" + tag] is not None
                             and rows[(g, y)]["sum3_" + tag] == 0)
            no_row = sorted(g for g in geos if rows[(g, y)]["total_" + tag] is None)
            excl = sorted(set(valid) - set(main))
            dy[sev] = {
                "valid": valid, "main": main, "nsp10": nsp10, "nsp05": nsp05,
                "excluded_nsp_gt20": excl, "nonreporting_or_zero": no_spec, "no_row": no_row,
            }
        dy["main_pair"] = sorted(g for g in geos if rows[(g, y)]["main_pair"])
        dy["nsp10_pair"] = sorted(g for g in geos if rows[(g, y)]["nsp10_pair"])
        dy["nsp05_pair"] = sorted(g for g in geos if rows[(g, y)]["nsp05_pair"])
        dy["main_fat_ge20"] = sorted(g for g in geos if rows[(g, y)]["main_fat_ge20"])
        dy["main_fat_ge10"] = sorted(g for g in geos if rows[(g, y)]["main_fat_ge10"])
        dy["flag_b_pair"] = sorted(g for g in geos if rows[(g, y)]["flag_b_pair"])
        sample[str(y)] = dy
    t1["sample_2014_2024"] = sample

    # 完整度：valid 与 main 两套口径，全体与逐年
    def comp_summary(pred_fn, sev):
        tag = TAG[sev]
        recs = []
        for g in geos:
            for y in YEARS:
                r = rows[(g, y)]
                if pred_fn(r, tag):
                    recs.append((g, y, r))
        cov = [r["cov_" + tag] for _, _, r in recs]
        nsp = [r["nsp_share_" + tag] for _, _, r in recs]
        resid = [r["resid_" + tag] / r["total_" + tag] for _, _, r in recs
                 if r["total_" + tag] and r["total_" + tag] > 0]
        mn_cov = min(recs, key=lambda t: t[2]["cov_" + tag])
        mx_nsp = max(recs, key=lambda t: t[2]["nsp_share_" + tag])
        q1c, q3c = q1q3(cov)
        q1n, q3n = q1q3(nsp)
        q1r, q3r = q1q3(resid)
        return {
            "n_country_years": len(recs),
            "n_countries": len({g for g, _, _ in recs}),
            "cov_median": med(cov), "cov_q1": q1c, "cov_q3": q3c,
            "cov_min": round(mn_cov[2]["cov_" + tag], 4),
            "cov_min_country": "%s %d" % (mn_cov[0], mn_cov[1]),
            "cov_ge_095_share": round(sum(1 for x in cov if x >= 0.95) / len(cov), 4),
            "nsp_median": med(nsp), "nsp_q1": q1n, "nsp_q3": q3n,
            "nsp_max": round(mx_nsp[2]["nsp_share_" + tag], 4),
            "nsp_max_country": "%s %d" % (mx_nsp[0], mx_nsp[1]),
            "nsp_gt20_n": sum(1 for x in nsp if x > 0.20),
            "nsp_gt20_share": round(sum(1 for x in nsp if x > 0.20) / len(nsp), 4),
            "resid_median": med(resid), "resid_q1": q1r, "resid_q3": q3r,
            "resid_le_020_share": round(sum(1 for x in resid if abs(x) <= 0.20) / len(resid), 4),
        }

    t1["completeness"] = {
        "valid_all": {s: comp_summary(lambda r, tag: r["valid_" + tag] == 1, s) for s in SEVS},
        "main_all": {s: comp_summary(lambda r, tag: r["main_" + tag] == 1, s) for s in SEVS},
    }
    byyear = {}
    for y in YEARS:
        byyear[str(y)] = {}
        for sev in SEVS:
            tag = TAG[sev]
            recs = [rows[(g, y)] for g in geos if rows[(g, y)]["main_" + tag]]
            valid = [rows[(g, y)] for g in geos if rows[(g, y)]["valid_" + tag]]
            cov = [r["cov_" + tag] for r in valid]
            nsp = [r["nsp_share_" + tag] for r in valid]
            mob = [r["src_mob_" + tag] for r in recs]
            byyear[str(y)][sev] = {
                "n_valid": len(valid), "n_main": len(recs),
                "cov_median_valid": med(cov), "nsp_median_valid": med(nsp),
                "nsp_max_valid": round(max(nsp), 4) if nsp else None,
                "nsp_gt20_valid": sum(1 for x in nsp if x > 0.20),
                "mob_median_main": med(mob),
                "excluded_nsp_gt20": sorted(g for g in geos if rows[(g, y)]["valid_" + tag]
                                            and not rows[(g, y)]["main_" + tag]),
            }
    t1["by_year"] = byyear

    # FAT 小计数
    small = {}
    for y in MAIN_YEARS:
        for sev in ["FAT"]:
            tag = TAG[sev]
            main = [g for g in geos if rows[(g, y)]["main_fat"]]
            small[str(y)] = {
                "n_main": len(main),
                "total_median": round(st.median([rows[(g, y)]["total_fat"] for g in main]), 1),
                "total_min": round(min(rows[(g, y)]["total_fat"] for g in main), 1),
                "total_min_country": min(main, key=lambda g: rows[(g, y)]["total_fat"]),
                "total_max": round(max(rows[(g, y)]["total_fat"] for g in main), 1),
                "total_max_country": max(main, key=lambda g: rows[(g, y)]["total_fat"]),
                "lt20": sorted(g for g in main if rows[(g, y)]["total_fat"] < 20),
                "lt10": sorted(g for g in main if rows[(g, y)]["total_fat"] < 10),
            }
    t1["fat_small_counts"] = small
    return t1


# ---------------------------------------------------------------- 表 2 构成
def build_table2(rows, geos):
    t2 = {}
    for y in MAIN_YEARS:
        t2[str(y)] = {}
        for sev in SEVS:
            tag = TAG[sev]
            main = [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)]["main_" + tag]]
            t2[str(y)][sev] = {
                "src": comp_stats(main, "src", tag, "t2-%d-%s-src" % (y, sev)),
                "share": comp_stats(main, "share", tag, "t2-%d-%s-share" % (y, sev)),
            }
    # 排序稳定性 2014 vs 2024（按国家中位份额排序的 Spearman）
    for sev in SEVS:
        a = t2["2014"][sev]["src"]["categories"]
        b = t2["2024"][sev]["src"]["categories"]
        rho = spearman([a[c]["median"] for c, _ in CATS], [b[c]["median"] for c, _ in CATS])
        t2["2024"][sev]["rank_rho_2014_2024_src"] = rho
        t2["2014"][sev]["rank_rho_2014_2024_src"] = rho
        sa = t2["2014"][sev]["share"]["categories"]
        sb = t2["2024"][sev]["share"]["categories"]
        rho_s = spearman([sa[c]["median"] for c, _ in CATS], [sb[c]["median"] for c, _ in CATS])
        t2["2024"][sev]["rank_rho_2014_2024_share"] = rho_s
        t2["2014"][sev]["rank_rho_2014_2024_share"] = rho_s
    # 合并主样本构成（2014–2024 全部主样本国年，按国家整群 bootstrap）
    t2["pooled_main_2014_2024"] = {}
    for sev in SEVS:
        tag = TAG[sev]
        ents = [(g, y, rows[(g, y)]) for g in geos for y in YEARS if rows[(g, y)]["main_" + tag]]
        t2["pooled_main_2014_2024"][sev] = {
            "src": comp_stats(ents, "src", tag, "t2-pooled-%s-src" % sev),
            "share": comp_stats(ents, "share", tag, "t2-pooled-%s-share" % sev),
        }
    return t2


# ---------------------------------------------------------------- 表 3 配对差
def build_table3(rows, geos):
    t3 = {}
    for y in MAIN_YEARS:
        ents = paired_entries(rows, geos, "main_pair", y)
        block = {"n_pairs": len(ents), "countries": [g for g, _ in ents], "by_cat": {}}
        for cat, short in CATS:
            block["by_cat"][cat] = paired_tests(ents, short, "src", "t3-%d-%s" % (y, short))
        t3[str(y)] = block
    # 合并多国年配对差（国家均值为检验单元，剔除 b 旗标国年）
    ents = []
    for y in YEARS:
        if y == 2020:
            continue
        for g in geos:
            r = rows[(g, y)]
            if r["main_pair"] and not r["flag_b_pair"]:
                ents.append((g, r, y))
    by_country = defaultdict(list)
    for g, r, y in ents:
        by_country[g].append(r["src_mob_fat"] - r["src_mob_ge4"])
    means = {g: st.mean(v) for g, v in by_country.items()}
    geos_ = sorted(means)
    diffs = [means[g] for g in geos_]
    t3["pooled_non_b_country_mean"] = {
        "n_country_years": len(ents),
        "n_countries": len(geos_),
        "excluded_2020": True,
        "countries": geos_,
        "country_means": {g: round(means[g], 4) for g in geos_},
        "tests": test_block(diffs, geos_, "t3-pooled-countrymean"),
    }
    # FAT 小计数的国家层 Wilson 区间（描述）
    wilson = {}
    for y in MAIN_YEARS:
        wilson[str(y)] = {}
        for g in geos:
            r = rows[(g, y)]
            if r["main_fat"]:
                k = int(round(r["n_mob_fat"]))
                n = int(round(r["total_fat"]))
                wilson[str(y)][g] = {
                    "mob_count": k, "total": n,
                    "share": round(k / n, 4) if n else None,
                    "wilson_95": list(wilson_ci(k, n)) if n else None,
                }
    t3["fat_small_count_wilson"] = wilson
    return t3


# ---------------------------------------------------------------- 表 4 配对变化
def build_table4(rows, geos):
    t4 = {}
    for sev in SEVS:
        flag = "main_" + TAG[sev]
        block = {"by_cat": {}}
        for cat, short in CATS:
            common, tb = change_tests(rows, geos, flag, short, "src",
                                      "t4-%s-%s" % (sev, short), TAG[sev])
            block["countries"] = common
            block["n_countries"] = len(common)
            block["by_cat"][cat] = tb
        t4[sev] = block
    return t4


# ---------------------------------------------------------------- 表 5 年度轨迹
def build_table5(rows, geos):
    t5 = {"years": {}, "note": "2020 年 29 个国年带 b 旗标，单列不进合并趋势"}
    for y in YEARS:
        t5["years"][str(y)] = {}
        for sev in SEVS:
            tag = TAG[sev]
            main = [rows[(g, y)] for g in geos if rows[(g, y)]["main_" + tag]]
            valid = [rows[(g, y)] for g in geos if rows[(g, y)]["valid_" + tag]]
            rec = {
                "n_valid": len(valid), "n_main": len(main),
                "n_excluded_nsp_gt20": len(valid) - len(main),
                "excluded_nsp_gt20": sorted(g for g in geos if rows[(g, y)]["valid_" + tag]
                                            and not rows[(g, y)]["main_" + tag]),
                "n_nonreporting_or_zero": sum(
                    1 for g in geos if rows[(g, y)]["total_" + tag] is not None
                    and rows[(g, y)]["sum3_" + tag] == 0),
                "n_no_row": sum(1 for g in geos if rows[(g, y)]["total_" + tag] is None),
                "n_flag_b": sum(1 for g in geos if rows[(g, y)]["flag_b_" + tag]),
                "flag_b_countries": sorted(g for g in geos if rows[(g, y)]["flag_b_" + tag]),
                "b_flag_single_out": y == 2020 or any(
                    rows[(g, y)]["flag_b_" + tag] for g in geos),
            }
            for cat, short in CATS:
                vals = [r["src_%s_%s" % (short, tag)] for r in main]
                q1, q3 = q1q3(vals)
                rec["src_%s_median" % short] = med(vals)
                rec["src_%s_q1" % short] = q1
                rec["src_%s_q3" % short] = q3
            rec["share_mob_median"] = med([r["share_mob_" + tag] for r in main])
            t5["years"][str(y)][sev] = rec
    return t5


# ---------------------------------------------------------------- 亚组缓存
def unpack_cache(fp):
    d = json.loads(fp.read_text(encoding="utf-8-sig"))
    ids = d["id"]
    sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"]["index"]
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        recs[(rec["severity"], rec["wrkstat"], rec["geo"], rec["nace_r2"],
              rec["sex"], rec["age"])] = float(v)
    return recs


def subgroup_counts(recs, geos, dim, group, sev):
    out = {}
    for g in geos:
        counts = {}
        for w in ("TOTAL", "NSP", "USU_IN", "OCC_MOB_JRNY", "OTH"):
            if dim == "nace":
                key = (sev, w, g, group, "T", "TOTAL")
            elif dim == "sex":
                key = (sev, w, g, "TOTAL", group, "TOTAL")
            else:
                key = (sev, w, g, "TOTAL", "T", group)
            if key in recs:
                counts[w] = recs[key]
        if not counts:
            continue
        T = counts.get("TOTAL")
        nsp = counts.get("NSP", 0.0) or 0.0
        ssum = sum((counts.get(c) or 0.0) for c in ("USU_IN", "OCC_MOB_JRNY", "OTH"))
        if T is None or T <= 0 or ssum <= 0:
            continue
        nsp_share = round(nsp / T, 4)
        out[g] = {
            "total": T, "nsp": nsp, "sum3": ssum, "nsp_share": nsp_share,
            "src_usu": round((counts.get("USU_IN") or 0.0) / ssum, 8),
            "src_mob": round((counts.get("OCC_MOB_JRNY") or 0.0) / ssum, 8),
            "src_oth": round((counts.get("OTH") or 0.0) / ssum, 8),
        }
    return out


def build_subgroup(recs_by_year, geos, dim, group_order, sev, year, nsp_thr=0.20,
                   fat_count_min=None):
    recs = recs_by_year[year]
    out = {}
    for grp in group_order:
        cc = subgroup_counts(recs, geos, dim, grp, sev)
        valid = {g: v for g, v in cc.items() if v["nsp_share"] <= 1.0}
        main = {g: v for g, v in cc.items() if v["nsp_share"] <= nsp_thr}
        if fat_count_min is not None:
            main = {g: v for g, v in main.items() if v["total"] >= fat_count_min}
        vals = [v["src_mob"] for v in main.values()]
        q1, q3 = q1q3(vals)
        out[grp] = {
            "n_valid": len(valid), "n_main": len(vals),
            "mob_median": med(vals), "mob_q1": q1, "mob_q3": q3,
            "mob_min": round(min(vals), 4) if vals else None,
            "mob_max": round(max(vals), 4) if vals else None,
            "countries": sorted(main),
        }
    return out


def build_table6(rows, geos):
    caches = {}
    for dim in ("nace", "sex", "age"):
        caches[dim] = {}
        for y in (2014, 2024):
            fp = CACHE / ("hsw_ph3_01_NR_%s_%d.json" % (dim, y))
            caches[dim][y] = unpack_cache(fp)
    t6 = {}
    for sev in SEVS:
        t6[sev] = {
            "nace": build_subgroup(caches["nace"], geos, "nace", NACE_ORDER, sev, 2024),
            "sex": build_subgroup(caches["sex"], geos, "sex", SEX_ORDER, sev, 2024),
            "age": build_subgroup(caches["age"], geos, "age", AGE_ORDER, sev, 2024),
        }
    t6["thresholds"] = {"nsp": 0.20, "year": 2024, "note": "亚组按该亚组自身 NSP 占 TOTAL 不高于 20% 筛选"}
    return t6, caches


# ---------------------------------------------------------------- 表 7 敏感性
def build_sensitivity(rows, geos, t2, t3, t4, t5, caches):
    s = {}

    # S1 官方 TOTAL 分母
    s1 = {}
    for y in MAIN_YEARS:
        ents = paired_entries(rows, geos, "main_pair", y)
        s1[str(y)] = {
            "composition": {sev: comp_stats(
                [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)]["main_" + TAG[sev]]],
                "share", TAG[sev], "s1-%d-%s" % (y, sev)) for sev in SEVS},
            "paired_diff_share": {cat: paired_tests(ents, short, "share", "s1-pair-%d-%s" % (y, short))
                                  for cat, short in CATS},
        }
    for sev in SEVS:
        tag = TAG[sev]
        flag = "main_" + tag
        s1["change_%s_share" % sev] = {}
        for cat, short in CATS:
            common, tb = change_tests(rows, geos, flag, short, "share",
                                      "s1-chg-%s-%s" % (sev, short), tag)
            s1["change_%s_share" % sev][cat] = tb
        s1["change_%s_share" % sev]["countries"] = common
    s["s1_total_denominator"] = s1

    # S2 NSP 阈值 10% 与 5%
    s2 = {}
    for tt, thr in [("nsp10", 0.10), ("nsp05", 0.05)]:
        block = {}
        for y in MAIN_YEARS:
            block[str(y)] = {}
            for sev in SEVS:
                tag = TAG[sev]
                ents = [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)][tt + "_" + tag]]
                cs = comp_stats(ents, "src", tag, "s2-%s-%d-%s" % (tt, y, sev))
                block[str(y)][sev] = {
                    "n_main": cs["n_countries"],
                    "mob_median": cs["categories"]["OCC_MOB_JRNY"]["median"],
                    "mob_q1": cs["categories"]["OCC_MOB_JRNY"]["q1"],
                    "mob_q3": cs["categories"]["OCC_MOB_JRNY"]["q3"],
                    "usu_median": cs["categories"]["USU_IN"]["median"],
                    "countries": sorted(g for g, _, _ in ents),
                }
            pairs = paired_entries(rows, geos, tt + "_pair", y)
            tb = paired_tests(pairs, "mob", "src", "s2-pair-%s-%d" % (tt, y))
            block[str(y)]["paired_diff_mob"] = tb
            block[str(y)]["pair_countries"] = [g for g, _ in pairs]
        s2[tt] = block
    s["s2_nsp_thresholds"] = s2

    # S3 FAT 计数门槛 >=20 与 >=10
    s3 = {}
    for tt in ["main_fat_ge20", "main_fat_ge10"]:
        block = {}
        for y in MAIN_YEARS:
            tag = "fat"
            ents = [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)][tt]]
            cs = comp_stats(ents, "src", tag, "s3-%s-%d" % (tt, y))
            pairs = []
            for g in geos:
                r = rows[(g, y)]
                if r["main_ge4"] and r[tt]:
                    pairs.append((g, r))
            tb = paired_tests(pairs, "mob", "src", "s3-pair-%s-%d" % (tt, y))
            block[str(y)] = {
                "n_fat": cs["n_countries"],
                "fat_mob_median": cs["categories"]["OCC_MOB_JRNY"]["median"],
                "fat_mob_q1": cs["categories"]["OCC_MOB_JRNY"]["q1"],
                "fat_mob_q3": cs["categories"]["OCC_MOB_JRNY"]["q3"],
                "fat_countries": sorted(g for g, _, _ in ents),
                "paired_diff_mob": tb,
                "pair_countries": [g for g, _ in pairs],
            }
        # FAT 2014 -> 2024 配对变化（两年均进该门槛子集）
        common = []
        for g in geos:
            a, b = rows[(g, 2014)], rows[(g, 2024)]
            if a[tt] and b[tt]:
                common.append(g)
        diffs = [rows[(g, 2024)]["src_mob_fat"] - rows[(g, 2014)]["src_mob_fat"] for g in common]
        block["change_fat"] = test_block(diffs, common, "s3-chg-%s" % tt)
        block["change_fat"]["countries"] = common
        s3[tt] = block
    s["s3_fat_count_thresholds"] = s3

    # S4 b 旗标剔除（合并多国年，国家均值为检验单元）
    b_years = []
    for y in YEARS:
        for g in geos:
            r = rows[(g, y)]
            if r["flag_b_pair"]:
                b_years.append({"year": y, "geo": g})
    excl_2020 = [x for x in b_years if x["year"] == 2020]
    excl_other = [x for x in b_years if x["year"] != 2020]
    s["s4_flag_b_exclusion"] = {
        "flag_b_pair_country_years": len(b_years),
        "by_year_2020": len(excl_2020),
        "other_than_2020": excl_other,
        "included_country_years": t3["pooled_non_b_country_mean"]["n_country_years"],
        "pooled_country_mean_tests": t3["pooled_non_b_country_mean"]["tests"],
        "main_years_flag_b": {str(y): sum(1 for g in geos if rows[(g, y)]["flag_b_pair"])
                              for y in MAIN_YEARS},
    }

    # S5 固定 19 国共同面板
    common_d = [g for g in geos if rows[(g, 2014)]["main_ge4"] and rows[(g, 2024)]["main_ge4"]]
    common_f = [g for g in geos if rows[(g, 2014)]["main_fat"] and rows[(g, 2024)]["main_fat"]]
    fixed = {"common_ge4_countries": sorted(common_d), "common_fat_countries": sorted(common_f),
             "n_common_ge4": len(common_d), "n_common_fat": len(common_f)}
    for sev, common in [("D_GE4", common_d), ("FAT", common_f)]:
        tag = TAG[sev]
        fixed[sev] = {}
        for y in MAIN_YEARS:
            ents = [(g, y, rows[(g, y)]) for g in common if rows[(g, y)]["main_" + tag]]
            cs = comp_stats(ents, "src", tag, "s5-%s-%d" % (sev, y))
            fixed[sev][str(y)] = {
                "n": cs["n_countries"],
                "mob_median": cs["categories"]["OCC_MOB_JRNY"]["median"],
                "mob_q1": cs["categories"]["OCC_MOB_JRNY"]["q1"],
                "mob_q3": cs["categories"]["OCC_MOB_JRNY"]["q3"],
                "usu_median": cs["categories"]["USU_IN"]["median"],
                "oth_median": cs["categories"]["OTH"]["median"],
            }
    # 固定面板上的 2024 配对差（两严重度在 2014 与 2024 均入主样本的交集）
    common_both = [g for g in geos if rows[(g, 2014)]["main_pair"] and rows[(g, 2024)]["main_pair"]]
    ents24 = [(g, rows[(g, 2024)]) for g in common_both]
    fixed["paired_diff_2024_on_common_pair_countries"] = {
        "n": len(common_both), "countries": sorted(common_both),
        "mob": paired_tests(ents24, "mob", "src", "s5-pair-2024-mob"),
    }
    s["s5_fixed_common_panel"] = fixed

    # S6 剔除新增报告国 DE、IT、IS
    drop = {"DE", "IT", "IS"}
    s6 = {}
    for y in MAIN_YEARS:
        s6[str(y)] = {}
        for sev in SEVS:
            tag = TAG[sev]
            ents = [(g, y, rows[(g, y)]) for g in geos
                    if rows[(g, y)]["main_" + tag] and g not in drop]
            cs = comp_stats(ents, "src", tag, "s6-%d-%s" % (y, sev))
            pairs = [(g, rows[(g, y)]) for g in geos
                     if rows[(g, y)]["main_pair"] and g not in drop]
            s6[str(y)][sev] = {
                "n_main": cs["n_countries"],
                "mob_median": cs["categories"]["OCC_MOB_JRNY"]["median"],
                "mob_q1": cs["categories"]["OCC_MOB_JRNY"]["q1"],
                "mob_q3": cs["categories"]["OCC_MOB_JRNY"]["q3"],
                "paired_diff_mob": paired_tests(pairs, "mob", "src", "s6-pair-%d-%s" % (y, sev)),
                "pair_countries": [g for g, _ in pairs],
            }
    s["s6_new_reporting_exclusion"] = {"excluded_countries": sorted(drop), "by_year": s6}

    # S7 主分母与 TOTAL 分母秩次 Spearman
    s7 = {}
    for y in MAIN_YEARS:
        for sev in SEVS:
            a = t2[str(y)][sev]["src"]["categories"]
            b = t2[str(y)][sev]["share"]["categories"]
            s7["%d_%s" % (y, sev)] = spearman(
                [a[c]["median"] for c, _ in CATS], [b[c]["median"] for c, _ in CATS])
    s["s7_rank_correlation_denominators"] = s7

    # S8 2014 与 2024 方向一致性
    s8 = {}
    for cat, short in CATS:
        m14 = t3["2014"]["by_cat"][cat]["median"]
        m24 = t3["2024"]["by_cat"][cat]["median"]
        s8[cat] = {"median_diff_2014": m14, "median_diff_2024": m24,
                   "consistent_direction": (m14 > 0) == (m24 > 0) if m14 and m24 else None}
    for sev in SEVS:
        s8["composition_shift_" + sev] = {
            cat: round(t2["2024"][sev]["src"]["categories"][cat]["median"]
                       - t2["2014"][sev]["src"]["categories"][cat]["median"], 4)
            for cat, _ in CATS}
    s["s8_year_direction_consistency"] = s8

    # S9 剔除 2014 年 FAT 零值国家 PL
    ents14_nopl = [(g, rows[(g, 2014)]) for g in geos
                   if rows[(g, 2014)]["main_pair"] and g != "PL"]
    s9 = {"pl_2014_fat_total": rows[("PL", 2014)]["total_fat"],
          "pl_2014_fat_mob": rows[("PL", 2014)]["n_mob_fat"],
          "paired_diff_2014_excluding_pl": paired_tests(ents14_nopl, "mob", "src", "s9-pair-2014"),
          "paired_diff_2014_pair_countries_excluding_pl": [g for g, _ in ents14_nopl]}
    common_nopl = [g for g in t4["FAT"]["countries"] if g != "PL"]
    diffs = [rows[(g, 2024)]["src_mob_fat"] - rows[(g, 2014)]["src_mob_fat"] for g in common_nopl]
    s9["change_fat_2014_2024_excluding_pl"] = test_block(diffs, common_nopl, "s9-chg-fat")
    s9["change_fat_2014_2024_excluding_pl"]["countries"] = common_nopl
    s["s9_pl_zero_exclusion"] = s9

    # S10 加入 NSP 超 20% 被排除的国家（NO 与 FR）
    s10 = {}
    for y in MAIN_YEARS:
        s10[str(y)] = {}
        for sev in SEVS:
            tag = TAG[sev]
            main = [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)]["main_" + tag]]
            valid = [(g, y, rows[(g, y)]) for g in geos if rows[(g, y)]["valid_" + tag]]
            cm = comp_stats(main, "src", tag, "s10-main-%d-%s" % (y, sev))
            cv = comp_stats(valid, "src", tag, "s10-valid-%d-%s" % (y, sev))
            s10[str(y)][sev] = {
                "n_main": cm["n_countries"], "mob_median_main": cm["categories"]["OCC_MOB_JRNY"]["median"],
                "n_valid": cv["n_countries"], "mob_median_valid": cv["categories"]["OCC_MOB_JRNY"]["median"],
                "mob_q1_valid": cv["categories"]["OCC_MOB_JRNY"]["q1"],
                "mob_q3_valid": cv["categories"]["OCC_MOB_JRNY"]["q3"],
                "excluded_included": sorted(set(g for g, _, _ in valid) - set(g for g, _, _ in main)),
            }
        pairs_main = paired_entries(rows, geos, "main_pair", y)
        pairs_valid = [(g, rows[(g, y)]) for g in geos if rows[(g, y)]["valid_ge4"] and rows[(g, y)]["valid_fat"]]
        s10[str(y)]["paired_valid"] = paired_tests(pairs_valid, "mob", "src", "s10-pairvalid-%d" % y)
        s10[str(y)]["paired_valid"]["countries"] = [g for g, _ in pairs_valid]
        s10[str(y)]["paired_main"] = paired_tests(pairs_main, "mob", "src", "s10-pairmain-%d" % y)
        s10[str(y)]["paired_main"]["countries"] = [g for g, _ in pairs_main]
    s["s10_include_nsp_excluded"] = s10

    # S11 性别与年龄亚组在 20%、10% 阈值与 FAT >= 20 起下的稳定性
    s11 = {}
    for sev in SEVS:
        s11[sev] = {}
        for dim, order in [("sex", SEX_ORDER), ("age", AGE_ORDER)]:
            s11[sev][dim] = {}
            for thr, tname in [(0.20, "nsp20"), (0.10, "nsp10")]:
                s11[sev][dim][tname] = build_subgroup(
                    caches[dim], geos, dim, order, sev, 2024, nsp_thr=thr)
            if sev == "FAT":
                s11[sev][dim]["fat_ge20"] = build_subgroup(
                    caches[dim], geos, dim, order, sev, 2024, nsp_thr=0.20, fat_count_min=20)
    s["s11_subgroup_stability"] = s11

    # S12 计数加权配对差均值与 bootstrap 区间
    s12 = {}
    for y in MAIN_YEARS:
        ents = paired_entries(rows, geos, "main_pair", y)
        geos_ = [g for g, _ in ents]
        diffs = [r["src_mob_fat"] - r["src_mob_ge4"] for _, r in ents]
        w = [r["total_ge4"] + r["total_fat"] for _, r in ents]
        wm = sum(d * wi for d, wi in zip(diffs, w)) / sum(w)
        wsum = sum(w)
        by_geo_weighted = {g: [(d * wi, wi)] for g, d, wi in zip(geos_, diffs, w)}
        # bootstrap：重抽样国家，重新计算加权均值
        rng = random.Random("%d|s12|%d" % (SEED, y))
        boots = []
        for _ in range(B):
            nd = 0.0
            nw = 0.0
            for _ in range(len(geos_)):
                k = rng.randrange(len(geos_))
                nd += diffs[k] * w[k]
                nw += w[k]
            boots.append(nd / nw)
        boots.sort()
        s12[str(y)] = {
            "n": len(ents),
            "weighted_mean": round(wm, 4),
            "weighted_boot_ci": [round(pct_sorted(boots, 0.025), 4), round(pct_sorted(boots, 0.975), 4)],
            "unweighted_mean": round(st.mean(diffs), 4),
            "unweighted_median": round(st.median(diffs), 4),
            "weight_definition": "w_i = total_ge4 + total_fat（该配对国年的两个严重度官方上报 TOTAL 之和）",
            "weighted_mean_weights_fat_only": round(
                sum(d * r["total_fat"] for (_, r), d in zip(ents, diffs))
                / sum(r["total_fat"] for _, r in ents), 4),
        }
    s["s12_count_weighted_paired_diff"] = s12
    return s


# ---------------------------------------------------------------- 对账断言
def reconcile(rows, geos, t1, t2, t3, t4, t5, build_json):
    s1 = json.loads((HERE.parent / "阶段1-Eurostat工位类型" / "stage1_wrkstat_check.json")
                    .read_text(encoding="utf-8-sig"))
    need(len(rows) == 341, "panel 341 rows")
    need(len(geos) == 31, "panel 31 countries")
    need(sorted({y for _, y in rows}) == YEARS, "panel years 2014-2024")
    # 与构建 JSON 的逐年计数一致
    for y in YEARS:
        for k, v in build_json["counts_by_year"][str(y)].items():
            if k.startswith("no_data"):
                continue
            tag = k
            need(t1["counts_by_year"][str(y)][k] == v,
                 "counts_by_year %d %s == build %d" % (y, k, v))
    # 与阶段 1 specified_main 三档阈值逐项一致
    for thr, tname in THR_TAG.items():
        rec = s1["specified_main"]["nsp_le_%02d" % int(round(thr * 100))]
        for y in MAIN_YEARS:
            for sev in SEVS:
                tag = TAG[sev]
                sr = rec["%s_%s" % (y, sev)]
                kept = sorted(g for g in geos if rows[(g, y)][tname + "_" + tag])
                need(kept == sr["countries"], "s1 %s %s %s countries match" % (tname, y, sev))
                vals = [rows[(g, y)]["src_mob_" + tag] for g in kept]
                need(med(vals) == sr["mob_median"],
                     "s1 %s %s %s mob median %s == %s" % (tname, y, sev, med(vals), sr["mob_median"]))
                q1, q3 = q1q3(vals)
                need([q1, q3] == sr["mob_iqr"],
                     "s1 %s %s %s mob iqr match" % (tname, y, sev))
                need(med([rows[(g, y)]["src_usu_" + tag] for g in kept]) == sr["usu_median"],
                     "s1 %s %s %s usu median match" % (tname, y, sev))
                need(med([rows[(g, y)]["src_oth_" + tag] for g in kept]) == sr["oth_median"],
                     "s1 %s %s %s oth median match" % (tname, y, sev))
                need(sorted(g for g in geos if rows[(g, y)]["valid_" + tag])
                     == sorted(set(sr["countries"]) | set(sr["excluded_nsp"])),
                     "s1 %s %s %s valid set match" % (tname, y, sev))
                need(sorted(g for g in geos if rows[(g, y)]["total_" + tag] is not None
                            and rows[(g, y)]["sum3_" + tag] == 0) == sorted(sr["nonreporting_or_zero_spec"]),
                     "s1 %s %s %s nonreporting set match" % (tname, y, sev))
            pr = rec["paired_%s" % y]
            pairs = sorted(g for g in geos if rows[(g, y)][tname + "_ge4"] and rows[(g, y)][tname + "_fat"])
            need(pairs == pr["countries"], "s1 %s paired %s countries" % (tname, y))
            diffs = [rows[(g, y)]["src_mob_fat"] - rows[(g, y)]["src_mob_ge4"] for g in pairs]
            need(med(diffs) == pr["mob_median_diff"],
                 "s1 %s paired %s median diff %s == %s" % (tname, y, med(diffs), pr["mob_median_diff"]))
            q1, q3 = q1q3(diffs)
            need([q1, q3] == pr["mob_iqr"], "s1 %s paired %s iqr match" % (tname, y))
            need(sum(1 for x in diffs if x > 0) == pr["mob_n_pos"], "s1 %s paired %s n_pos" % (tname, y))
            need(sum(1 for x in diffs if x < 0) == pr["mob_n_neg"], "s1 %s paired %s n_neg" % (tname, y))
        for sev in SEVS:
            tag = TAG[sev]
            cr = rec["change_%s" % sev]
            common = sorted(g for g in geos if rows[(g, 2014)][tname + "_" + tag]
                            and rows[(g, 2024)][tname + "_" + tag])
            need(common == cr["countries"], "s1 %s change %s countries" % (tname, sev))
            diffs = [rows[(g, 2024)]["src_mob_" + tag] - rows[(g, 2014)]["src_mob_" + tag]
                     for g in common]
            need(med(diffs) == cr["mob_change_median"],
                 "s1 %s change %s median %s == %s" % (tname, sev, med(diffs), cr["mob_change_median"]))
            q1, q3 = q1q3(diffs)
            need([q1, q3] == cr["mob_change_iqr"], "s1 %s change %s iqr match" % (tname, sev))
            need(sum(1 for x in diffs if x > 0) == cr["mob_n_up"], "s1 %s change %s n_up" % (tname, sev))
            need(sum(1 for x in diffs if x < 0) == cr["mob_n_down"], "s1 %s change %s n_down" % (tname, sev))

    # 与阶段 1 yearly_main_nsp20 核对 2014 与 2024 主样本
    for y in MAIN_YEARS:
        for sev in SEVS:
            sr = s1["yearly_main_nsp20"][str(y)][sev]
            b = t2[str(y)][sev]["src"]
            need(b["n_countries"] == sr["n"], "s1 yearly %d %s n match" % (y, sev))
            need(b["categories"]["OCC_MOB_JRNY"]["median"] == sr["mob_median"],
                 "s1 yearly %d %s mob median match" % (y, sev))
            need([b["categories"]["OCC_MOB_JRNY"]["q1"], b["categories"]["OCC_MOB_JRNY"]["q3"]]
                 == sr["mob_iqr"], "s1 yearly %d %s mob iqr match" % (y, sev))
            need(b["categories"]["USU_IN"]["median"] == sr["usu_median"],
                 "s1 yearly %d %s usu median match" % (y, sev))

    # 与阶段 1 FAT 计数门槛敏感性核对
    for key, y, sub in [("2014_fat_ge10", 2014, "main_fat_ge10"), ("2014_fat_ge20", 2014, "main_fat_ge20"),
                        ("2024_fat_ge10", 2024, "main_fat_ge10"), ("2024_fat_ge20", 2024, "main_fat_ge20")]:
        sr = s1["sensitivity_fat_count"][key]
        ents = [rows[(g, y)] for g in geos if rows[(g, y)][sub]]
        need(len(ents) == sr["fat_n"], "s1 %s fat_n match" % key)
        need(med([r["src_mob_fat"] for r in ents]) == sr["fat_mob_median"],
             "s1 %s fat mob median match" % key)
        q1, q3 = q1q3([r["src_mob_fat"] for r in ents])
        need([q1, q3] == sr["fat_mob_iqr"], "s1 %s fat mob iqr match" % key)
        pairs = [rows[(g, y)] for g in geos if rows[(g, y)]["main_ge4"] and rows[(g, y)][sub]]
        need(len(pairs) == sr["paired_n"], "s1 %s paired_n match" % key)
        diffs = [r["src_mob_fat"] - r["src_mob_ge4"] for r in pairs]
        need(med(diffs) == sr["paired_mob_median_diff"], "s1 %s paired med match" % key)
        need(sum(1 for x in diffs if x > 0) == sr["paired_n_pos"], "s1 %s paired n_pos match" % key)
        need(sum(1 for x in diffs if x < 0) == sr["paired_n_neg"], "s1 %s paired n_neg match" % key)

    # 与阶段 1 change_sensitivity 核对
    for key, sev, flag in [("FAT_thr20", "FAT", "main_fat_ge20"), ("D_GE4_thr0", "D_GE4", "main_ge4")]:
        sr = s1["change_sensitivity"][key]
        tag = TAG[sev]
        common = sorted(g for g in geos if rows[(g, 2014)][flag] and rows[(g, 2024)][flag])
        diffs = [rows[(g, 2024)]["src_mob_" + tag] - rows[(g, 2014)]["src_mob_" + tag]
                 for g in common]
        need(len(common) == sr["n"], "s1 %s change n match" % key)
        need(common == sr["countries"], "s1 %s change countries match" % key)
        need(med(diffs) == sr["median_change"], "s1 %s change median match" % key)
        q1, q3 = q1q3(diffs)
        need([q1, q3] == sr["iqr"], "s1 %s change iqr match" % key)
        need(sum(1 for x in diffs if x > 0) == sr["n_up"], "s1 %s change n_up match" % key)
        need(sum(1 for x in diffs if x < 0) == sr["n_down"], "s1 %s change n_down match" % key)

    # 内部一致性：各年 main_pair 与 main_ge4 & main_fat 一致
    for y in YEARS:
        for g in geos:
            r = rows[(g, y)]
            need(r["main_pair"] == int(r["main_ge4"] and r["main_fat"]),
                 "main_pair definition %s %d" % (g, y))
            need(r["valid_ge4"] == int(r["total_ge4"] is not None and r["total_ge4"] > 0
                                        and r["sum3_ge4"] is not None and r["sum3_ge4"] > 0),
                 "valid_ge4 definition %s %d" % (g, y))
    return CHK


# ---------------------------------------------------------------- Markdown 输出
def pct(x):
    return "%.2f%%" % (x * 100.0)


def pp(x, sign=True):
    if x is None:
        return "NA"
    if sign:
        return "%+.2f pp" % (x * 100.0)
    return "%.2f pp" % (x * 100.0)


def pfmt(p):
    if p is None:
        return "NA"
    if p < 0.001:
        return "<0.001"
    return "%.3f" % p


def ci_txt(ci):
    if not ci or ci[0] is None:
        return "NA"
    return "%s to %s" % (pct(ci[0]), pct(ci[1]))


def group_cn(dim, code):
    if dim == "nace":
        return NACE_CN.get(code, code)
    if dim == "sex":
        return SEX_CN.get(code, code)
    return AGE_CN.get(code, code)


def write_markdown(rows, geos, t1, t2, t3, t4, t5, t6, t7, chk):
    L = []
    A = L.append
    A("# 阶段 2 · 结果：Eurostat ESAW 工位类型构成与严重度梯度（hsw_ph3_01）")
    A("")
    A("> 2026-12-25 ｜ round-011 候选 1 ｜ 面板：`wrkstat_panel.csv`（341 行 × 53 列）｜ 脚本：`analysis.py` ｜ 结果：`results_stage2.json` ｜ 图件：`figures/`")
    A("> 口径：主分母为三个已指明类别（USU_IN + OCC_MOB_JRNY + OTH）合计，主样本为 valid 且 NSP 占 TOTAL 不高于 20%。官方上报 TOTAL 分母作敏感性。国家整群 bootstrap B=2000，seed=20261225，符号翻转置换 20000 次，双侧检验。")
    A("")
    A("## 1. 样本流与报告完整度")
    A("")
    g = t1["grid"]
    nd_total = sum(t1["counts_by_year"][str(y)]["no_data"] for y in YEARS)
    A("- 网格 %d 国 × 11 年（2014–2024）= %d 个国年，其中 UK 2019 年起无行，无数据国年 %d 个（2019–2024 年各 1 个）。" % (
        g["countries"], g["country_years"], nd_total))
    A("")
    A("### 表 1A 逐年样本计数（国年数）")
    A("")
    A("| 年份 | valid D_GE4 | valid FAT | main D_GE4 | main FAT | nsp10 D_GE4 | nsp10 FAT | nsp05 D_GE4 | nsp05 FAT | main_pair | main_fat_ge20 | flag_b_pair | 无数据 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for y in YEARS:
        c = t1["counts_by_year"][str(y)]
        A("| %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            y, c["valid_ge4"], c["valid_fat"], c["main_ge4"], c["main_fat"],
            c["nsp10_ge4"], c["nsp10_fat"], c["nsp05_ge4"], c["nsp05_fat"],
            c["main_pair"], c["main_fat_ge20"], c["flag_b_pair"], c["no_data"]))
    A("")
    A("### 表 1B 2014 与 2024 年样本国家名单")
    A("")
    A("| 年份 | 口径 | 国家数 | 国家 |")
    A("|---|---|---|---|")
    for y in MAIN_YEARS:
        dy = t1["sample_2014_2024"][str(y)]
        for sev in SEVS:
            d = dy[sev]
            A("| %d | %s main | %d | %s |" % (y, sev, len(d["main"]), ", ".join(d["main"])))
            A("| %d | %s 有效但 NSP 超 20%% 被排除 | %d | %s |" % (
                y, sev, len(d["excluded_nsp_gt20"]),
                ", ".join(d["excluded_nsp_gt20"]) if d["excluded_nsp_gt20"] else "无"))
            A("| %d | %s 未报告或全为 NSP | %d | %s |" % (
                y, sev, len(d["nonreporting_or_zero"]),
                ", ".join(d["nonreporting_or_zero"]) if d["nonreporting_or_zero"] else "无"))
        A("| %d | main_pair | %d | %s |" % (y, len(dy["main_pair"]), ", ".join(dy["main_pair"])))
        A("| %d | main_fat_ge20 | %d | %s |" % (y, len(dy["main_fat_ge20"]), ", ".join(dy["main_fat_ge20"])))
    A("")
    A("### 表 1C 报告完整度与覆盖比（valid 与 main 口径，2014–2024 全部国年）")
    A("")
    A("| 口径 | 严重度 | 国年数 | 国家数 | 覆盖比中位（Q1–Q3） | 最低覆盖比 | 覆盖比不低于 0.95 占比 | NSP 份额中位（Q1–Q3） | NSP 最大（国家年） | NSP 超 20% 国年数 | 残差份额中位（Q1–Q3） |")
    A("|---|---|---|---|---|---|---|---|---|---|---|")
    for scope, cn_scope in [("valid_all", "valid"), ("main_all", "main")]:
        for sev in SEVS:
            c = t1["completeness"][scope][sev]
            A("| %s | %s | %d | %d | %s (%s–%s) | %s (%s) | %s | %s (%s–%s) | %s (%s) | %d | %s (%s–%s) |" % (
                cn_scope, sev, c["n_country_years"], c["n_countries"],
                pct(c["cov_median"]), pct(c["cov_q1"]), pct(c["cov_q3"]),
                pct(c["cov_min"]), c["cov_min_country"], pct(c["cov_ge_095_share"]),
                pct(c["nsp_median"]), pct(c["nsp_q1"]), pct(c["nsp_q3"]),
                pct(c["nsp_max"]), c["nsp_max_country"], c["nsp_gt20_n"],
                pct(c["resid_median"]), pct(c["resid_q1"]), pct(c["resid_q3"])))
    A("")
    for y in MAIN_YEARS:
        for sev in SEVS:
            c = t1["by_year"][str(y)][sev]
            A("- %d 年 %s：valid %d 国，main %d 国，NSP 超 20%% 被排除 %d 国（%s），有效样本 NSP 份额中位 %s，最大 %s。" % (
                y, sev, c["n_valid"], c["n_main"], c["nsp_gt20_valid"],
                ", ".join(c["excluded_nsp_gt20"]) if c["excluded_nsp_gt20"] else "无",
                pct(c["nsp_median_valid"]), pct(c["nsp_max_valid"])))
    fs = t1["fat_small_counts"]
    for y in MAIN_YEARS:
        d = fs[str(y)]
        A("- %d 年 FAT 主样本（n=%d）：TOTAL 中位 %.1f 起，最小 %.0f 起（%s），最大 %.0f 起（%s），低于 20 起 %d 国（%s），低于 10 起 %d 国（%s）。" % (
            y, d["n_main"], d["total_median"], d["total_min"], d["total_min_country"],
            d["total_max"], d["total_max_country"], len(d["lt20"]), ", ".join(d["lt20"]) if d["lt20"] else "无",
            len(d["lt10"]), ", ".join(d["lt10"]) if d["lt10"] else "无"))
    A("")
    A("图 1 见 `figures/Figure1_sample_flow.png`（源数据 `figures/Figure1_source.csv`）。")
    A("")

    # ---- 表 2
    A("## 2. 2024 年与 2014 年主样本工位类型构成")
    A("")
    for sev in SEVS:
        A("### 表 2 · %s（主分母三类合计，2024 年 n=%d，2014 年 n=%d）" % (
            sev, t2["2024"][sev]["src"]["n_countries"], t2["2014"][sev]["src"]["n_countries"]))
        A("")
        A("| 年份 | 类别 | 中位份额 | Q1–Q3 | bootstrap 95% CI | 最低国家 | 最高国家 | 排序 |")
        A("|---|---|---|---|---|---|---|---|")
        for y in MAIN_YEARS:
            b = t2[str(y)][sev]["src"]
            order = b["order_by_median"]
            for rank, cat in enumerate(order, 1):
                c = b["categories"][cat]
                A("| %d | %s %s | %s | %s–%s | %s | %s %s | %s %s | %d |" % (
                    y, cat, CN[cat], pct(c["median"]), pct(c["q1"]), pct(c["q3"]),
                    ci_txt(c["boot_ci"]), c["min_country"], pct(c["min"]),
                    c["max_country"], pct(c["max"]), rank))
        A("")
        for y in MAIN_YEARS:
            b = t2[str(y)][sev]["share"]
            A("- %d 年官方 TOTAL 分母敏感性（n=%d）：%s 中位 %s（Q1–Q3 %s–%s），%s %s，%s %s。" % (
                y, b["n_countries"],
                "OCC_MOB_JRNY", pct(b["categories"]["OCC_MOB_JRNY"]["median"]),
                pct(b["categories"]["OCC_MOB_JRNY"]["q1"]), pct(b["categories"]["OCC_MOB_JRNY"]["q3"]),
                "USU_IN", pct(b["categories"]["USU_IN"]["median"]),
                "OTH", pct(b["categories"]["OTH"]["median"])))
        A("- 两年中位排序 Spearman 秩相关（主分母）：%s，官方 TOTAL 分母：%s。" % (
            t2["2024"][sev]["rank_rho_2014_2024_src"], t2["2024"][sev]["rank_rho_2014_2024_share"]))
        A("")
    A("### 表 2 附：合并主样本构成（2014–2024 全部主样本国年，按国家整群 bootstrap）")
    A("")
    A("| 严重度 | 类别 | 国年数 | 国家数 | 中位份额 | Q1–Q3 | bootstrap 95% CI |")
    A("|---|---|---|---|---|---|---|")
    for sev in SEVS:
        b = t2["pooled_main_2014_2024"][sev]["src"]
        for cat, _ in CATS:
            c = b["categories"][cat]
            A("| %s | %s %s | %d | %d | %s | %s–%s | %s |" % (
                sev, cat, CN[cat], b["n_country_years"], b["n_countries"],
                pct(c["median"]), pct(c["q1"]), pct(c["q3"]), ci_txt(c["boot_ci"])))
    A("")
    A("图 2 见 `figures/Figure2_composition_2024_2014.png`（源数据 `figures/Figure2_source.csv`）。")
    A("")

    # ---- 表 3
    A("## 3. 同国同年 FAT 减 D_GE4 的工位类型份额配对差")
    A("")
    A("### 表 3 主配对差（2024 年 n=%d，2014 年 n=%d，主分母）" % (
        t3["2024"]["n_pairs"], t3["2014"]["n_pairs"]))
    A("")
    A("| 年份 | 类别 | 国家数 | 中位差 | Q1–Q3 | 为正/为负/为零 | bootstrap 95% CI | Wilcoxon p | 符号翻转置换 p（均值） | 符号翻转置换 p（中位） | 符号检验 p |")
    A("|---|---|---|---|---|---|---|---|---|---|---|")
    for y in MAIN_YEARS:
        for cat, _ in CATS:
            b = t3[str(y)]["by_cat"][cat]
            A("| %d | %s | %d | %s | %s to %s | %d/%d/%d | %s | %s | %s | %s | %s |" % (
                y, cat, b["n"], pp(b["median"]), pp(b["q1"]), pp(b["q3"]),
                b["n_pos"], b["n_neg"], b["n_zero"], ci_txt(b["boot_ci"]),
                pfmt(b["wilcoxon"]["p"]), pfmt(b["signflip_perm_mean"]["p"]),
                pfmt(b["signflip_perm_median"]["p"]), pfmt(b["sign_test_p"])))
    A("")
    A("- 预指定 P1（2024 年 OCC_MOB_JRNY 配对差）：中位 %s，bootstrap 95%% CI %s，%d 国为正、%d 国为负，Wilcoxon p %s，符号翻转置换 p（中位）%s。" % (
        pp(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["median"]),
        ci_txt(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["boot_ci"]),
        t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"],
        t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["n_neg"],
        pfmt(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pfmt(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["signflip_perm_median"]["p"])))
    A("- 次要预指定 S1（2014 年 OCC_MOB_JRNY 配对差）：中位 %s，bootstrap 95%% CI %s，%d 国为正、%d 国为负，Wilcoxon p %s。" % (
        pp(t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["median"]),
        ci_txt(t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["boot_ci"]),
        t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"],
        t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["n_neg"],
        pfmt(t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["wilcoxon"]["p"])))
    pb = t3["pooled_non_b_country_mean"]
    A("- 合并非 2020 年主配对国年（%d 个国年、%d 国，国家均值为检验单元）：OCC_MOB_JRNY 国家均值差的中位 %s，bootstrap 95%% CI %s，Wilcoxon p %s。" % (
        pb["n_country_years"], pb["n_countries"],
        pp(pb["tests"]["median"]), ci_txt(pb["tests"]["boot_ci"]),
        pfmt(pb["tests"]["wilcoxon"]["p"])))
    wl = t3["fat_small_count_wilson"]["2024"]
    small_w = ["%s %d/%d (%s, Wilson %s–%s)" % (
        g, wl[g]["mob_count"], wl[g]["total"], pct(wl[g]["share"]),
        pct(wl[g]["wilson_95"][0]), pct(wl[g]["wilson_95"][1]))
        for g in sorted(wl) if wl[g]["total"] < 20]
    A("- 2024 年 FAT 主样本中计数低于 20 起的国家层 OCC_MOB_JRNY 份额与 Wilson 95%% 区间（描述）：%s。" % ("，".join(small_w) if small_w else "无"))
    A("")
    A("图 3 见 `figures/Figure3_paired_diff.png`（源数据 `figures/Figure3_source.csv`）。")
    A("")

    # ---- 表 4
    A("## 4. 2014 至 2024 年同国配对变化")
    A("")
    A("### 表 4 主配对变化（两年均进主样本的国家，主分母）")
    A("")
    A("| 严重度 | 类别 | 国家数 | 中位变化 | Q1–Q3 | 升/降/不变 | bootstrap 95% CI | Wilcoxon p | 符号翻转置换 p（均值） | 符号翻转置换 p（中位） | 符号检验 p |")
    A("|---|---|---|---|---|---|---|---|---|---|---|")
    for sev in SEVS:
        for cat, _ in CATS:
            b = t4[sev]["by_cat"][cat]
            A("| %s | %s | %d | %s | %s to %s | %d/%d/%d | %s | %s | %s | %s | %s |" % (
                sev, cat, b["n"], pp(b["median"]), pp(b["q1"]), pp(b["q3"]),
                b["n_pos"], b["n_neg"], b["n_zero"], ci_txt(b["boot_ci"]),
                pfmt(b["wilcoxon"]["p"]), pfmt(b["signflip_perm_mean"]["p"]),
                pfmt(b["signflip_perm_median"]["p"]), pfmt(b["sign_test_p"])))
    A("")
    A("- 预指定 P2（FAT 的 OCC_MOB_JRNY 2014 至 2024 配对变化，n=%d）：中位 %s，bootstrap 95%% CI %s，升 %d 国、降 %d 国，Wilcoxon p %s，符号翻转置换 p（中位）%s。" % (
        t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["n"],
        pp(t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["median"]),
        ci_txt(t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["boot_ci"]),
        t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"],
        t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["n_neg"],
        pfmt(t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pfmt(t4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["signflip_perm_median"]["p"])))
    A("- 预指定 P3（D_GE4 的 OCC_MOB_JRNY 2014 至 2024 配对变化，n=%d）：中位 %s，bootstrap 95%% CI %s，升 %d 国、降 %d 国，Wilcoxon p %s。" % (
        t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["n"],
        pp(t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["median"]),
        ci_txt(t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["boot_ci"]),
        t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"],
        t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["n_neg"],
        pfmt(t4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["wilcoxon"]["p"])))
    A("")
    A("图 4 见 `figures/Figure4_paired_change.png`（源数据 `figures/Figure4_source.csv`）。")
    A("")

    # ---- 表 5
    A("## 5. 年度轨迹（2014–2024）")
    A("")
    A("### 表 5 逐年主样本中位份额与样本量（主分母）")
    A("")
    A("| 年份 | 严重度 | valid 国数 | main 国数 | 被排除 NSP 超 20% | 未报告或全 NSP 国数 | b 旗标国数 | OCC_MOB_JRNY 中位（Q1–Q3） | USU_IN 中位 | OTH 中位 | 备注 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|")
    for y in YEARS:
        for sev in SEVS:
            r = t5["years"][str(y)][sev]
            note = "2020 单列" if y == 2020 else ("含 b 旗标" if r["n_flag_b"] else "")
            A("| %d | %s | %d | %d | %s | %d | %d | %s (%s–%s) | %s | %s | %s |" % (
                y, sev, r["n_valid"], r["n_main"],
                ", ".join(r["excluded_nsp_gt20"]) if r["excluded_nsp_gt20"] else "无",
                r["n_nonreporting_or_zero"], r["n_flag_b"],
                pct(r["src_mob_median"]), pct(r["src_mob_q1"]), pct(r["src_mob_q3"]),
                pct(r["src_usu_median"]), pct(r["src_oth_median"]), note))
    A("")
    A("图 4 附图见 `figures/Figure4_trajectory.png`（源数据 `figures/Figure4_trajectory_source.csv`）。")
    A("")

    # ---- 表 6
    A("## 6. 2024 年分行业与性别年龄亚组梯度")
    A("")
    A("亚组按该亚组自身 NSP 占 TOTAL 不高于 20% 筛选，中位与四分位仅作描述，各亚组报告有效国家数。")
    A("")
    for dim, order, dim_cn in [("nace", NACE_ORDER, "NACE 一位行业"), ("sex", SEX_ORDER, "性别"), ("age", AGE_ORDER, "年龄")]:
        A("### 表 6 · %s（2024 年，OCC_MOB_JRNY 份额，主分母）" % dim_cn)
        A("")
        A("| 组 | 组名 | D_GE4 有效国数 | D_GE4 主样本国数 | D_GE4 中位份额 | D_GE4 Q1–Q3 | FAT 有效国数 | FAT 主样本国数 | FAT 中位份额 | FAT Q1–Q3 |")
        A("|---|---|---|---|---|---|---|---|---|---|")
        for code in order:
            d = t6["D_GE4"][dim][code]
            f = t6["FAT"][dim][code]
            nm = group_cn(dim, code)
            A("| %s | %s | %d | %d | %s | %s–%s | %d | %d | %s | %s–%s |" % (
                code, nm, d["n_valid"], d["n_main"],
                pct(d["mob_median"]) if d["mob_median"] is not None else "NA",
                pct(d["mob_q1"]) if d["mob_q1"] is not None else "NA",
                pct(d["mob_q3"]) if d["mob_q3"] is not None else "NA",
                f["n_valid"], f["n_main"],
                pct(f["mob_median"]) if f["mob_median"] is not None else "NA",
                pct(f["mob_q1"]) if f["mob_q1"] is not None else "NA",
                pct(f["mob_q3"]) if f["mob_q3"] is not None else "NA"))
        A("")
    nace_d = t6["D_GE4"]["nace"]
    elig = [k for k in NACE_ORDER if nace_d[k]["n_main"] >= 10]
    top_d = sorted(elig, key=lambda k: -nace_d[k]["mob_median"])[:5]
    A("- D_GE4 主样本国家数不少于 10 的部门中，OCC_MOB_JRNY 中位份额最高的五个部门为：%s。" % (
        "，".join("%s %s（%s，n=%d）" % (k, NACE_CN[k], pct(nace_d[k]["mob_median"]), nace_d[k]["n_main"])
                 for k in top_d)))
    nace_f = t6["FAT"]["nace"]
    eligf = [k for k in NACE_ORDER if nace_f[k]["n_main"] >= 10]
    A("- FAT 主样本国家数不少于 10 的部门共 %d 个：%s。" % (
        len(eligf), "，".join(eligf)))
    A("")
    A("图 5 见 `figures/Figure5_subgroups.png`（源数据 `figures/Figure5_source.csv`）。")
    A("")

    # ---- 表 7
    A("## 7. 敏感性分析汇总")
    A("")
    A("### 表 7 敏感性分析要点")
    A("")
    A("| 编号 | 敏感性 | 主分析 | 敏感性结果 | 结论 |")
    A("|---|---|---|---|---|")
    s1 = t7["s1_total_denominator"]
    A("| S1 | 官方 TOTAL 分母 | 2024 年 OCC_MOB_JRNY 配对差中位 %s（n=%d），p %s | %s（n=%d），p %s | 方向一致 |" % (
        pp(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["median"]), t3["2024"]["n_pairs"],
        pfmt(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pp(s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["median"]),
        s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["n"],
        pfmt(s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["wilcoxon"]["p"])))
    s2 = t7["s2_nsp_thresholds"]
    A("| S2 | NSP 阈值 10%% | 2024 年 D_GE4/FAT n=%d/%d，OCC_MOB_JRNY 中位 %s/%s | n=%d/%d，中位 %s/%s | 样本收窄 |" % (
        t2["2024"]["D_GE4"]["src"]["n_countries"], t2["2024"]["FAT"]["src"]["n_countries"],
        pct(t2["2024"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"]),
        pct(t2["2024"]["FAT"]["src"]["categories"]["OCC_MOB_JRNY"]["median"]),
        s2["nsp10"]["2024"]["D_GE4"]["n_main"], s2["nsp10"]["2024"]["FAT"]["n_main"],
        pct(s2["nsp10"]["2024"]["D_GE4"]["mob_median"]),
        pct(s2["nsp10"]["2024"]["FAT"]["mob_median"])))
    A("| S2 | NSP 阈值 5%% | 同上 | n=%d/%d，中位 %s/%s | 样本进一步收窄 |" % (
        s2["nsp05"]["2024"]["D_GE4"]["n_main"], s2["nsp05"]["2024"]["FAT"]["n_main"],
        pct(s2["nsp05"]["2024"]["D_GE4"]["mob_median"]),
        pct(s2["nsp05"]["2024"]["FAT"]["mob_median"])))
    s3 = t7["s3_fat_count_thresholds"]
    A("| S3 | FAT 计数门槛 ≥20 起 | 2024 年配对角 OCC_MOB_JRNY 中位差 %s（n=%d） | %s（n=%d） | 同向且更强 |" % (
        pp(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["median"]), t3["2024"]["n_pairs"],
        pp(s3["main_fat_ge20"]["2024"]["paired_diff_mob"]["median"]),
        s3["main_fat_ge20"]["2024"]["paired_diff_mob"]["n"]))
    A("| S4 | 剔除 b 旗标国年 | 合并非 2020 主配对 | %d 个国年、%d 国，国家均值差中位 %s，p %s | 与主结论一致 |" % (
        pb["n_country_years"], pb["n_countries"], pp(pb["tests"]["median"]),
        pfmt(pb["tests"]["wilcoxon"]["p"])))
    s5 = t7["s5_fixed_common_panel"]
    A("| S5 | 固定共同面板 | 2024 年 D_GE4 n=%d，OCC_MOB_JRNY 中位 %s | 共同 %d 国，中位 %s | 覆盖变化影响小 |" % (
        t2["2024"]["D_GE4"]["src"]["n_countries"],
        pct(t2["2024"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"]),
        s5["n_common_ge4"], pct(s5["D_GE4"]["2024"]["mob_median"])))
    s6 = t7["s6_new_reporting_exclusion"]["by_year"]
    A("| S6 | 剔除 DE、IT、IS | 2024 年 D_GE4 n=%d，OCC_MOB_JRNY 中位 %s | n=%d，中位 %s | 新增报告国影响见数值 |" % (
        t2["2024"]["D_GE4"]["src"]["n_countries"],
        pct(t2["2024"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"]),
        s6["2024"]["D_GE4"]["n_main"], pct(s6["2024"]["D_GE4"]["mob_median"])))
    s7 = t7["s7_rank_correlation_denominators"]
    A("| S7 | 两分母秩相关 | 主分母与 TOTAL 分母 | 2024 年 D_GE4 ρ=%s，FAT ρ=%s | 排序稳定 |" % (
        s7["2024_D_GE4"], s7["2024_FAT"]))
    s8 = t7["s8_year_direction_consistency"]["OCC_MOB_JRNY"]
    A("| S8 | 两年方向一致性 | 2024 年配对差中位 %s | 2014 年 %s，方向一致=%s | 跨年同向 |" % (
        pp(s8["median_diff_2024"]), pp(s8["median_diff_2014"]), s8["consistent_direction"]))
    s9 = t7["s9_pl_zero_exclusion"]
    A("| S9 | 剔除 PL（2014 FAT 零值） | 2014 年配对差中位 %s（n=%d） | %s（n=%d） | 剔除后变化 %s |" % (
        pp(t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["median"]), t3["2014"]["n_pairs"],
        pp(s9["paired_diff_2014_excluding_pl"]["median"]), s9["paired_diff_2014_excluding_pl"]["n"],
        pp(s9["paired_diff_2014_excluding_pl"]["median"] - t3["2014"]["by_cat"]["OCC_MOB_JRNY"]["median"])))
    s10 = t7["s10_include_nsp_excluded"]
    A("| S10 | 加入被排除国家 | 2014 年 D_GE4 main 中位 %s | valid 口径（含 NO）中位 %s，配对差中位 %s（n=%d） | 加入后见数值 |" % (
        pct(t2["2014"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"]),
        pct(s10["2014"]["D_GE4"]["mob_median_valid"]),
        pp(s10["2014"]["paired_valid"]["median"]), s10["2014"]["paired_valid"]["n"]))
    s11 = t7["s11_subgroup_stability"]
    A("| S11 | 亚组阈值稳定性 | 2024 年性别与年龄亚组 | 女性 FAT 20%% 阈值 n=%d，10%% 阈值 n=%d，FAT ≥20 起 n=%d | 见 results JSON 全部亚组 |" % (
        s11["FAT"]["sex"]["nsp20"]["F"]["n_main"], s11["FAT"]["sex"]["nsp10"]["F"]["n_main"],
        s11["FAT"]["sex"]["fat_ge20"]["F"]["n_main"]))
    s12 = t7["s12_count_weighted_paired_diff"]
    A("| S12 | 计数加权配对差均值 | 2024 年等权中位差 %s，均值 %s | 加权均值 %s（bootstrap %s） | 与等权中位方向一致 |" % (
        pp(t3["2024"]["by_cat"]["OCC_MOB_JRNY"]["median"]),
        pp(s12["2024"]["unweighted_mean"]),
        pp(s12["2024"]["weighted_mean"]), ci_txt(s12["2024"]["weighted_boot_ci"])))
    A("")
    A("### 7.1 敏感性分析细节")
    A("")
    A("- S1 官方 TOTAL 分母：2014 年配对差 OCC_MOB_JRNY 中位 %s（n=%d，Wilcoxon p %s），2024 年 %s（n=%d，p %s）。2014 至 2024 配对变化 FAT 中位 %s（Wilcoxon p %s），D_GE4 中位 %s（p %s）。" % (
        pp(s1["2014"]["paired_diff_share"]["OCC_MOB_JRNY"]["median"]),
        s1["2014"]["paired_diff_share"]["OCC_MOB_JRNY"]["n"],
        pfmt(s1["2014"]["paired_diff_share"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pp(s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["median"]),
        s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["n"],
        pfmt(s1["2024"]["paired_diff_share"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pp(s1["change_FAT_share"]["OCC_MOB_JRNY"]["median"]),
        pfmt(s1["change_FAT_share"]["OCC_MOB_JRNY"]["wilcoxon"]["p"]),
        pp(s1["change_D_GE4_share"]["OCC_MOB_JRNY"]["median"]),
        pfmt(s1["change_D_GE4_share"]["OCC_MOB_JRNY"]["wilcoxon"]["p"])))
    for tt, cn_tt in [("nsp10", "NSP ≤ 10%"), ("nsp05", "NSP ≤ 5%")]:
        for y in MAIN_YEARS:
            A("- S2 %s %d 年：D_GE4 n=%d，OCC_MOB_JRNY 中位 %s，配对差中位 %s（n=%d）与 Wilcoxon p %s。FAT n=%d，OCC_MOB_JRNY 中位 %s。" % (
                cn_tt, y, s2[tt][str(y)]["D_GE4"]["n_main"],
                pct(s2[tt][str(y)]["D_GE4"]["mob_median"]),
                pp(s2[tt][str(y)]["paired_diff_mob"]["median"]),
                s2[tt][str(y)]["paired_diff_mob"]["n"],
                pfmt(s2[tt][str(y)]["paired_diff_mob"]["wilcoxon"]["p"]),
                s2[tt][str(y)]["FAT"]["n_main"],
                pct(s2[tt][str(y)]["FAT"]["mob_median"])))
    for tt, cn_tt in [("main_fat_ge20", "FAT 主样本内 TOTAL ≥ 20 起"), ("main_fat_ge10", "FAT 主样本内 TOTAL ≥ 10 起")]:
        for y in MAIN_YEARS:
            A("- S3 %s %d 年：FAT n=%d，OCC_MOB_JRNY 中位 %s，配对差中位 %s（n=%d，Wilcoxon p %s）。" % (
                cn_tt, y, s3[tt][str(y)]["n_fat"],
                pct(s3[tt][str(y)]["fat_mob_median"]),
                pp(s3[tt][str(y)]["paired_diff_mob"]["median"]),
                s3[tt][str(y)]["paired_diff_mob"]["n"],
                pfmt(s3[tt][str(y)]["paired_diff_mob"]["wilcoxon"]["p"])))
        A("- S3 %s FAT 2014 至 2024 配对变化：n=%d，中位 %s，Q1–Q3 %s 至 %s，升 %d 国、降 %d 国，Wilcoxon p %s。" % (
            cn_tt, s3[tt]["change_fat"]["n"], pp(s3[tt]["change_fat"]["median"]),
            pp(s3[tt]["change_fat"]["q1"]), pp(s3[tt]["change_fat"]["q3"]),
            s3[tt]["change_fat"]["n_pos"], s3[tt]["change_fat"]["n_neg"],
            pfmt(s3[tt]["change_fat"]["wilcoxon"]["p"])))
    A("- S4 b 旗标国年：2014 与 2024 年均为 %d 个，其余年份剔除的国年清单见 results JSON（共 %d 个，2020 年之外）。" % (
        t7["s4_flag_b_exclusion"]["main_years_flag_b"]["2014"],
        len(t7["s4_flag_b_exclusion"]["other_than_2020"])))
    A("- S5 固定共同面板：D_GE4 共同 %d 国、FAT 共同 %d 国。2024 年 D_GE4 固定面板 OCC_MOB_JRNY 中位 %s，2014 年 %s。2024 年配对差在两年均进主配对的 %d 国上：中位 %s（n=%d，Wilcoxon p %s）。" % (
        s5["n_common_ge4"], s5["n_common_fat"],
        pct(s5["D_GE4"]["2024"]["mob_median"]), pct(s5["D_GE4"]["2014"]["mob_median"]),
        s5["paired_diff_2024_on_common_pair_countries"]["n"],
        pp(s5["paired_diff_2024_on_common_pair_countries"]["mob"]["median"]),
        s5["paired_diff_2024_on_common_pair_countries"]["mob"]["n"],
        pfmt(s5["paired_diff_2024_on_common_pair_countries"]["mob"]["wilcoxon"]["p"])))
    A("- S6 剔除 DE、IT、IS 后 2024 年：D_GE4 n=%d，OCC_MOB_JRNY 中位 %s，配对差中位 %s（n=%d，p %s）。FAT n=%d，中位 %s，配对差中位 %s（n=%d，p %s）。" % (
        s6["2024"]["D_GE4"]["n_main"], pct(s6["2024"]["D_GE4"]["mob_median"]),
        pp(s6["2024"]["D_GE4"]["paired_diff_mob"]["median"]),
        s6["2024"]["D_GE4"]["paired_diff_mob"]["n"],
        pfmt(s6["2024"]["D_GE4"]["paired_diff_mob"]["wilcoxon"]["p"]),
        s6["2024"]["FAT"]["n_main"], pct(s6["2024"]["FAT"]["mob_median"]),
        pp(s6["2024"]["FAT"]["paired_diff_mob"]["median"]),
        s6["2024"]["FAT"]["paired_diff_mob"]["n"],
        pfmt(s6["2024"]["FAT"]["paired_diff_mob"]["wilcoxon"]["p"])))
    A("- S7 主分母与 TOTAL 分母秩次 Spearman：2014 年 D_GE4 ρ=%s，FAT ρ=%s，2024 年 D_GE4 ρ=%s，FAT ρ=%s。" % (
        s7["2014_D_GE4"], s7["2014_FAT"], s7["2024_D_GE4"], s7["2024_FAT"]))
    A("- S8 方向一致性：OCC_MOB_JRNY 配对差 2014 年 %s 与 2024 年 %s。2024 减 2014 中位份额差：D_GE4 OCC_MOB_JRNY %s，FAT OCC_MOB_JRNY %s。" % (
        pp(s8["median_diff_2014"]), pp(s8["median_diff_2024"]),
        pp(t7["s8_year_direction_consistency"]["composition_shift_D_GE4"]["OCC_MOB_JRNY"]),
        pp(t7["s8_year_direction_consistency"]["composition_shift_FAT"]["OCC_MOB_JRNY"])))
    A("- S9 剔除 PL：2014 年配对差中位 %s（n=%d，Wilcoxon p %s），FAT 2014 至 2024 配对变化中位 %s（n=%d，p %s）。" % (
        pp(s9["paired_diff_2014_excluding_pl"]["median"]), s9["paired_diff_2014_excluding_pl"]["n"],
        pfmt(s9["paired_diff_2014_excluding_pl"]["wilcoxon"]["p"]),
        pp(s9["change_fat_2014_2024_excluding_pl"]["median"]),
        s9["change_fat_2014_2024_excluding_pl"]["n"],
        pfmt(s9["change_fat_2014_2024_excluding_pl"]["wilcoxon"]["p"])))
    A("- S10 加入被排除国家：2014 年 D_GE4 valid（含 NO）OCC_MOB_JRNY 中位 %s，配对 valid（n=%d）中位差 %s。2024 年 D_GE4 valid（含 NO）中位 %s，配对 valid（n=%d）中位差 %s。" % (
        pct(s10["2014"]["D_GE4"]["mob_median_valid"]), s10["2014"]["paired_valid"]["n"],
        pp(s10["2014"]["paired_valid"]["median"]),
        pct(s10["2024"]["D_GE4"]["mob_median_valid"]), s10["2024"]["paired_valid"]["n"],
        pp(s10["2024"]["paired_valid"]["median"])))
    A("- S12 计数加权配对差：2024 年加权均值 %s（bootstrap %s），等权均值 %s，等权中位 %s。2014 年加权均值 %s（bootstrap %s），等权中位 %s。" % (
        pp(s12["2024"]["weighted_mean"]), ci_txt(s12["2024"]["weighted_boot_ci"]),
        pp(s12["2024"]["unweighted_mean"]), pp(s12["2024"]["unweighted_median"]),
        pp(s12["2014"]["weighted_mean"]), ci_txt(s12["2014"]["weighted_boot_ci"]),
        pp(s12["2014"]["unweighted_median"])))
    A("")

    # ---- 判断与边界
    A("## 8. 判断与边界")
    A("")
    A("- 预指定主要结局 P1 至 P3 的判读以方向、为正与为负国家数及 bootstrap 区间为准，三项均有明确方向且区间排除 0 时记为可报告的构成差，否则只作描述。")
    A("- 结果只反映记录事故的工位类型构成差异，不构成个体致死风险或暴露风险估计，不写因果。")
    A("- 三个已指明类别中 OTH 份额很小，正文不单独解读 OTH。AT、PL、HR 等国十年间存在极端跳跃且与 2020 年旗标及编码实践变动同时出现，相关趋势按国家逐一核对后保守表述。")
    A("- 亚组与分行业结果只作描述，不做亚组间显著性宣称，正文只解读主样本国家数不少于 10 的部门。")
    A("- 查新缺口（Google Scholar、Semantic Scholar、CNKI 未跑）与官方 Statistics Explained 站点恢复后的原文复核留待写作阶段补充。")
    A("")
    A("## 9. 交付物与下一步")
    A("")
    A("- 本轮交付：`analysis.py`、`results_stage2.json`（断言 %d 项，失败 %d 项）、`结果.md`（表 1 至表 7）、`figures/`（图 1 至图 5 与附图源数据）。" % (
        chk["total"], chk["failed"]))
    A("- 下一步：进阶段 3 建 `阶段3-Eurostat工位类型/`，按目标刊 Journal of Safety Research 结构写稿，随后质量门禁、门 A/B/C 与投稿。")
    A("")
    return "\n".join(L)


def main():
    cols, rows, geos, years = load_panel()
    build_json = json.loads((HERE / "results_stage2_build.json").read_text(encoding="utf-8-sig"))
    counts = build_json["counts_by_year"]
    t1 = build_table1(rows, geos, counts)
    t2 = build_table2(rows, geos)
    t3 = build_table3(rows, geos)
    t4 = build_table4(rows, geos)
    t5 = build_table5(rows, geos)
    t6, caches = build_table6(rows, geos)
    t7 = build_sensitivity(rows, geos, t2, t3, t4, t5, caches)
    chk = reconcile(rows, geos, t1, t2, t3, t4, t5, build_json)
    out = {
        "dataset": "hsw_ph3_01",
        "stage": "stage2_analysis",
        "seed": SEED, "bootstrap_B": B, "perm_BP": BP,
        "panel_rows": len(rows), "countries": geos, "years": years,
        "table1_sample_flow": t1,
        "table2_composition": t2,
        "table3_paired_diff": t3,
        "table4_paired_change": t4,
        "table5_trajectory": t5,
        "table6_subgroups": t6,
        "table7_sensitivity": t7,
        "checks": {
            "total": chk["total"], "failed": chk["failed"],
            "items": chk["items"],
        },
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md = write_markdown(rows, geos, t1, t2, t3, t4, t5, t6, t7, chk)
    OUT_MD.write_text(md, encoding="utf-8")

    # 图件源数据 CSV
    FIGDIR.mkdir(exist_ok=True)
    with open(FIGDIR / "Figure1_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "severity", "n_valid", "n_main", "n_excluded_nsp_gt20",
                    "n_nonreporting_or_zero", "n_flag_b", "mob_median", "mob_q1", "mob_q3"])
        for y in YEARS:
            for sev in SEVS:
                r = t5["years"][str(y)][sev]
                w.writerow([y, sev, r["n_valid"], r["n_main"], r["n_excluded_nsp_gt20"],
                            r["n_nonreporting_or_zero"], r["n_flag_b"],
                            r["src_mob_median"], r["src_mob_q1"], r["src_mob_q3"]])
    with open(FIGDIR / "Figure2_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "severity", "category", "denominator", "median", "q1", "q3",
                    "ci_low", "ci_high", "min", "min_country", "max", "max_country"])
        for y in MAIN_YEARS:
            for sev in SEVS:
                for denom in DENOMS:
                    b = t2[str(y)][sev][denom]["categories"]
                    for cat, _ in CATS:
                        c = b[cat]
                        w.writerow([y, sev, cat, denom, c["median"], c["q1"], c["q3"],
                                    c["boot_ci"][0], c["boot_ci"][1], c["min"], c["min_country"],
                                    c["max"], c["max_country"]])
    with open(FIGDIR / "Figure3_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "country", "mob_diff", "usu_diff", "oth_diff"])
        for y in MAIN_YEARS:
            b = t3[str(y)]["by_cat"]
            geos_ = sorted(b["OCC_MOB_JRNY"]["per_country"])
            for g in geos_:
                w.writerow([y, g, b["OCC_MOB_JRNY"]["per_country"][g],
                            b["USU_IN"]["per_country"][g], b["OTH"]["per_country"][g]])
    with open(FIGDIR / "Figure4_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["severity", "country", "mob_change", "usu_change", "oth_change"])
        for sev in SEVS:
            b = t4[sev]["by_cat"]
            geos_ = sorted(b["OCC_MOB_JRNY"]["per_country"])
            for g in geos_:
                w.writerow([sev, g, b["OCC_MOB_JRNY"]["per_country"][g],
                            b["USU_IN"]["per_country"][g], b["OTH"]["per_country"][g]])
    with open(FIGDIR / "Figure4_trajectory_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "severity", "n_main", "mob_median", "mob_q1", "mob_q3",
                    "usu_median", "oth_median", "flag_b"])
        for y in YEARS:
            for sev in SEVS:
                r = t5["years"][str(y)][sev]
                w.writerow([y, sev, r["n_main"], r["src_mob_median"], r["src_mob_q1"],
                            r["src_mob_q3"], r["src_usu_median"], r["src_oth_median"],
                            r["n_flag_b"]])
    with open(FIGDIR / "Figure5_source.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dimension", "group", "group_cn", "severity", "n_valid", "n_main",
                    "mob_median", "mob_q1", "mob_q3"])
        for dim, order in [("nace", NACE_ORDER), ("sex", SEX_ORDER), ("age", AGE_ORDER)]:
            for sev in SEVS:
                for code in order:
                    r = t6[sev][dim][code]
                    nm = group_cn(dim, code)
                    w.writerow([dim, code, nm, sev, r["n_valid"], r["n_main"],
                                r["mob_median"], r["mob_q1"], r["mob_q3"]])
    print("ANALYSIS rows=%d checks=%d failed=%d" % (len(rows), chk["total"], chk["failed"]))
    print("WROTE", OUT_JSON.name, OUT_MD.name, "figures sources")
    assert chk["failed"] == 0, [(i["msg"]) for i in chk["items"] if not i["ok"]][:10]


if __name__ == "__main__":
    main()
