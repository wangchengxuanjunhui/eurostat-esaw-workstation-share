# -*- coding: utf-8 -*-
"""round-011 候选 1（Eurostat ESAW 工位类型构成与严重度梯度 hsw_ph3_01）阶段 2 图件。

离线只读 `results_stage2.json` 与 `figures/*_source.csv`，生成：
  Figure1_sample_flow.{png,tif}      样本流与报告完整度
  Figure2_composition_2024_2014.{png,tif}  2024 与 2014 年构成
  Figure3_paired_diff.{png,tif}      同国同年 FAT 减 D_GE4 配对差
  Figure4_paired_change.{png,tif}    2014 至 2024 同国配对变化
  Figure4_trajectory.{png,tif}       年度轨迹（图 4 附图）
  Figure5_subgroups.{png,tif}        2024 年分行业与性别年龄亚组
以及 figure_captions.md 与 verify_figures.json（数值断言）。
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(exist_ok=True)
RES = json.loads((HERE / "results_stage2.json").read_text(encoding="utf-8-sig"))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#7F7F7F"
LIGHT = "#A6CEE3"

CHECKS = []


def chk(cond, name):
    CHECKS.append({"name": name, "ok": bool(cond)})
    assert cond, name


def save(fig, stem):
    fig.savefig(OUT / (stem + ".png"), dpi=300, bbox_inches="tight")
    fig.savefig(OUT / (stem + ".tif"), dpi=600, bbox_inches="tight",
                pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    # 转 RGB 去掉 alpha（投稿系统要求）
    im = Image.open(OUT / (stem + ".tif"))
    if im.mode != "RGB":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1] if im.mode == "RGBA" else None)
        bg.save(OUT / (stem + ".tif"), compression="tiff_lzw", dpi=(600, 600))
        bg.save(OUT / (stem + ".png"), dpi=(300, 300))
    im2 = Image.open(OUT / (stem + ".tif"))
    chk(im2.size[0] > 1200, stem + " width > 1200 px")


T1 = RES["table1_sample_flow"]
T2 = RES["table2_composition"]
T3 = RES["table3_paired_diff"]
T4 = RES["table4_paired_change"]
T5 = RES["table5_trajectory"]
T6 = RES["table6_subgroups"]
T7 = RES["table7_sensitivity"]
YEARS = list(range(2014, 2025))

# ---------------------------------------------------------------- Figure 1
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
ax = axes[0]
for sev, col, mk in [("D_GE4", BLUE, "o"), ("FAT", ORANGE, "s")]:
    valid = [T1["by_year"][str(y)][sev]["n_valid"] for y in YEARS]
    main = [T1["by_year"][str(y)][sev]["n_main"] for y in YEARS]
    ax.plot(YEARS, valid, "--", color=col, alpha=0.55, lw=1.2,
            marker=mk, ms=3, mfc="white")
    ax.plot(YEARS, main, "-", color=col, lw=1.8, marker=mk, ms=4)
    ax.text(2024.15, main[-1], "%s main" % sev, color=col, va="center", fontsize=7.5)
ax.axvspan(2019.5, 2020.5, color=GREY, alpha=0.15, lw=0)
ax.text(2020, 15.4, "2020 b-flag\n(set aside)", ha="center", fontsize=7, color=GREY)
ax.set_xticks(YEARS)
ax.set_xticklabels([str(y) for y in YEARS], rotation=45)
ax.set_ylim(10, 26)
ax.set_xlim(2013.7, 2025.6)
ax.set_ylabel("Number of reporting countries")
ax.set_title("A  Valid and main-sample countries by year")
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=1.8, label="D_GE4 main"),
                   Line2D([0], [0], color=ORANGE, lw=1.8, label="FAT main"),
                   Line2D([0], [0], color=GREY, ls="--", lw=1.2, label="valid (both)")],
          loc="lower right", frameon=False, ncol=1)

ax = axes[1]
for sev, col, mk in [("D_GE4", BLUE, "o"), ("FAT", ORANGE, "s")]:
    med = [T1["by_year"][str(y)][sev]["nsp_median_valid"] * 100 for y in YEARS]
    mx = [T1["by_year"][str(y)][sev]["nsp_max_valid"] * 100 for y in YEARS]
    ax.plot(YEARS, med, "-", color=col, lw=1.5, marker=mk, ms=3.5,
            label="%s median" % sev)
    ax.plot(YEARS, mx, ":", color=col, lw=1.3, marker=mk, ms=3, mfc="white",
            label="%s max" % sev)
ax.axhline(20, color=GREY, ls="--", lw=1.0)
ax.text(2014.05, 22, "20% NSP threshold", color=GREY, fontsize=7.5)
ax.set_xticks(YEARS)
ax.set_xticklabels([str(y) for y in YEARS], rotation=45)
ax.set_ylim(-2, 105)
ax.set_ylabel("NSP share of TOTAL (%)")
ax.set_title("B  NSP share among valid country-years")
ax.legend(loc="center right", frameon=False, ncol=1, fontsize=7)
fig.tight_layout()
save(fig, "Figure1_sample_flow")

chk(T1["by_year"]["2024"]["D_GE4"]["n_main"] == 22, "2024 D_GE4 main 22")
chk(T1["by_year"]["2024"]["FAT"]["n_main"] == 23, "2024 FAT main 23")
chk(T1["by_year"]["2014"]["D_GE4"]["n_main"] == 19, "2014 D_GE4 main 19")
chk(T1["by_year"]["2014"]["FAT"]["n_main"] == 19, "2014 FAT main 19")

# ---------------------------------------------------------------- Figure 2
fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.0), sharey=True)
cats = ["OCC_MOB_JRNY", "USU_IN", "OTH"]
labels = {"OCC_MOB_JRNY": "Occasional or mobile\nworkstation (OCC_MOB_JRNY)",
          "USU_IN": "Usual workstation\n(USU_IN)",
          "OTH": "Other\n(OTH)"}
x = np.arange(len(cats))
w = 0.36
for ax, sev in zip(axes, ["D_GE4", "FAT"]):
    for i, (y, off, col, alpha) in enumerate([(2014, -w / 2, LIGHT, 1.0),
                                              (2024, w / 2, BLUE if sev == "D_GE4" else ORANGE, 1.0)]):
        b = T2[str(y)][sev]["src"]["categories"]
        vals = [b[c]["median"] * 100 for c in cats]
        lo = [(b[c]["median"] - b[c]["q1"]) * 100 for c in cats]
        hi = [(b[c]["q3"] - b[c]["median"]) * 100 for c in cats]
        ax.bar(x + off, vals, w, color=col, alpha=0.9 if y == 2024 else 0.55,
               label="%d main denominator" % y, edgecolor="none")
        ax.errorbar(x + off, vals, yerr=[lo, hi], fmt="none", ecolor="black",
                    elinewidth=1.0, capsize=2.5)
        # TOTAL 分母敏感性中位
        bs = T2[str(y)][sev]["share"]["categories"]
        vals_s = [bs[c]["median"] * 100 for c in cats]
        ax.scatter(x + off, vals_s, marker="D", s=18, facecolors="white",
                   edgecolors="black", linewidths=0.8, zorder=5)
    ax.set_xticks(x)
    ax.set_xticklabels([labels[c] for c in cats], fontsize=7.5)
    ax.set_title("%s (main sample, %d vs %d)" % (
        "Non-fatal D_GE4" if sev == "D_GE4" else "Fatal FAT",
        T2["2014"][sev]["src"]["n_countries"], T2["2024"][sev]["src"]["n_countries"]))
    ax.set_ylim(0, 102)
    ax.grid(axis="y", alpha=0.25, lw=0.5)
axes[0].set_ylabel("Median share of specified categories (%)")
handles = [
    plt.Rectangle((0, 0), 1, 1, color=LIGHT, alpha=0.55),
    plt.Rectangle((0, 0), 1, 1, color=BLUE),
    plt.Line2D([0], [0], color=ORANGE, lw=6),
    plt.Line2D([0], [0], color="black", marker="D", lw=0, markerfacecolor="white", ms=5),
]
labs = ["2014 main denominator", "2024 main denominator (D_GE4)",
        "2024 main denominator (FAT)", "TOTAL denominator median"]
fig.legend(handles, labs, loc="lower center", ncol=4, frameon=False, fontsize=7.5)
fig.tight_layout(rect=(0, 0.07, 1, 1))
save(fig, "Figure2_composition_2024_2014")

chk(T2["2024"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"] == 0.2356,
    "2024 D_GE4 mob median 0.2356")
chk(T2["2024"]["FAT"]["src"]["categories"]["OCC_MOB_JRNY"]["median"] == 0.5833,
    "2024 FAT mob median 0.5833")
chk(T2["2014"]["D_GE4"]["src"]["categories"]["OCC_MOB_JRNY"]["median"] == 0.2136,
    "2014 D_GE4 mob median 0.2136")
chk(T2["2014"]["FAT"]["src"]["categories"]["OCC_MOB_JRNY"]["median"] == 0.40,
    "2014 FAT mob median 0.40")

# ---------------------------------------------------------------- Figure 3
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.6), sharex=True)
for ax, y in zip(axes, ["2024", "2014"]):
    b = T3[y]["by_cat"]["OCC_MOB_JRNY"]
    per = b["per_country"]
    order = sorted(per, key=lambda g: per[g])
    vals = [per[g] * 100 for g in order]
    cols = [BLUE if v > 0 else (ORANGE if v < 0 else GREY) for v in vals]
    ax.hlines(range(len(order)), 0, vals, color=cols, lw=1.6)
    ax.scatter(vals, range(len(order)), color=cols, s=18, zorder=3)
    ax.axvline(0, color="black", lw=0.8)
    ax.axvline(b["median"] * 100, color=GREY, ls="--", lw=1.0)
    ax.text(0.97, 0.04, "median %+.2f pp\n%d/%d countries > 0" % (
                b["median"] * 100, b["n_pos"], b["n"]),
            fontsize=7.5, color="black", transform=ax.transAxes,
            ha="right", va="bottom")
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels(order, fontsize=6.5)
    ax.set_xlim(-45, 80)
    ax.set_xlabel("FAT minus D_GE4 share of OCC_MOB_JRNY (percentage points)")
    ax.set_title("%s paired difference (n = %d)" % (y, b["n"]))
    ax.grid(axis="x", alpha=0.25, lw=0.5)
fig.tight_layout()
save(fig, "Figure3_paired_diff")

chk(T3["2024"]["by_cat"]["OCC_MOB_JRNY"]["median"] == 0.2877, "2024 paired diff 0.2877")
chk(T3["2014"]["by_cat"]["OCC_MOB_JRNY"]["median"] == 0.17, "2014 paired diff 0.17")
chk(T3["2024"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"] == 19, "2024 paired diff 19 pos")
chk(T3["2014"]["by_cat"]["OCC_MOB_JRNY"]["n_pos"] == 17, "2014 paired diff 17 pos")

# ---------------------------------------------------------------- Figure 4
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.6), sharex=True)
for ax, sev in zip(axes, ["D_GE4", "FAT"]):
    b = T4[sev]["by_cat"]["OCC_MOB_JRNY"]
    per = b["per_country"]
    order = sorted(per, key=lambda g: per[g])
    vals = [per[g] * 100 for g in order]
    cols = [BLUE if v > 0 else ORANGE for v in vals]
    ax.hlines(range(len(order)), 0, vals, color=cols, lw=1.6)
    ax.scatter(vals, range(len(order)), color=cols, s=18, zorder=3)
    ax.axvline(0, color="black", lw=0.8)
    ax.axvline(b["median"] * 100, color=GREY, ls="--", lw=1.0)
    ax.text(0.97, 0.04, "median %+.2f pp\n%d up / %d down" % (
                b["median"] * 100, b["n_pos"], b["n_neg"]),
            fontsize=7.5, transform=ax.transAxes, ha="right", va="bottom")
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels(order, fontsize=6.5)
    ax.set_xlim(-70, 110)
    ax.set_xlabel("2014 to 2024 change in OCC_MOB_JRNY share (percentage points)")
    ax.set_title("%s (n = %d)" % (sev, b["n"]))
    ax.grid(axis="x", alpha=0.25, lw=0.5)
fig.tight_layout()
save(fig, "Figure4_paired_change")

chk(T4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["median"] == -0.0068, "D_GE4 change -0.0068")
chk(T4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["median"] == 0.0645, "FAT change 0.0645")
chk(T4["D_GE4"]["by_cat"]["OCC_MOB_JRNY"]["n"] == 19, "D_GE4 change n 19")
chk(T4["FAT"]["by_cat"]["OCC_MOB_JRNY"]["n"] == 19, "FAT change n 19")

# ---------------------------------------------------------------- Figure 4 附图：年度轨迹
fig, ax = plt.subplots(figsize=(8.0, 4.2))
for sev, col, mk in [("D_GE4", BLUE, "o"), ("FAT", ORANGE, "s")]:
    xs = [y for y in YEARS if y != 2020]
    med = [T5["years"][str(y)][sev]["src_mob_median"] * 100 for y in xs]
    q1 = [T5["years"][str(y)][sev]["src_mob_q1"] * 100 for y in xs]
    q3 = [T5["years"][str(y)][sev]["src_mob_q3"] * 100 for y in xs]
    ax.plot(xs, med, "-", color=col, lw=1.8, marker=mk, ms=4.5,
            label="%s median (OCC_MOB_JRNY)" % sev)
    ax.fill_between(xs, q1, q3, color=col, alpha=0.15, lw=0)
    y20 = 2020
    m20 = T5["years"]["2020"][sev]["src_mob_median"] * 100
    ax.scatter([y20], [m20], facecolors="white", edgecolors=col, s=45,
               marker=mk, zorder=4, linewidths=1.4)
ax.axvspan(2019.6, 2020.4, color=GREY, alpha=0.15, lw=0)
ax.text(2020, 72, "2020 b-flag\n(set aside)", ha="center", fontsize=7.5, color=GREY)
ax.set_xticks(YEARS)
ax.set_xticklabels([str(y) for y in YEARS], rotation=45)
ax.set_ylim(0, 80)
ax.set_xlim(2013.7, 2024.4)
ax.set_ylabel("OCC_MOB_JRNY share (%, median with IQR)")
ax.set_title("Annual trajectory in the main sample (NSP <= 20%)")
ax.legend(loc="lower right", frameon=False)
ax.grid(axis="y", alpha=0.25, lw=0.5)
fig.tight_layout()
save(fig, "Figure4_trajectory")

chk(T5["years"]["2024"]["D_GE4"]["src_mob_median"] == 0.2356, "traj 2024 D_GE4")
chk(T5["years"]["2024"]["FAT"]["src_mob_median"] == 0.5833, "traj 2024 FAT")
chk(T5["years"]["2020"]["D_GE4"]["n_flag_b"] == 29, "2020 b flags 29")

# ---------------------------------------------------------------- Figure 5
fig = plt.figure(figsize=(10.4, 7.8))
gs = fig.add_gridspec(2, 2, height_ratios=[1.45, 1.0], hspace=0.42, wspace=0.32)
ax = fig.add_subplot(gs[0, :])
nace_order = [k for k in T6["D_GE4"]["nace"]]
# 仅展示 D_GE4 或 FAT 主样本国家数 >= 10 的部门，共用一个排序（按 D_GE4 中位降序）
keep = [k for k in nace_order
        if T6["D_GE4"]["nace"][k]["n_main"] >= 10 and T6["FAT"]["nace"][k]["n_main"] >= 10]
keep = sorted(keep, key=lambda k: T6["D_GE4"]["nace"][k]["mob_median"])
ys = np.arange(len(keep))
for i, k in enumerate(keep):
    d = T6["D_GE4"]["nace"][k]
    f = T6["FAT"]["nace"][k]
    ax.hlines(i, d["mob_q1"] * 100, d["mob_q3"] * 100, color=BLUE, lw=1.4, alpha=0.55)
    ax.scatter(d["mob_median"] * 100, i, color=BLUE, s=24, zorder=3)
    ax.hlines(i, f["mob_q1"] * 100, f["mob_q3"] * 100, color=ORANGE, lw=1.4, alpha=0.55)
    ax.scatter(f["mob_median"] * 100, i, color=ORANGE, s=22, marker="s", zorder=3)
ax.set_yticks(ys)
ax.set_yticklabels(["%s %s (n=%d/%d)" % (
    k, {"A": "Agriculture", "B": "Mining", "C": "Manufacturing", "D": "Electricity",
                "E": "Water", "F": "Construction", "G": "Trade", "H": "Transport",
                "I": "Accommodation", "J": "Information", "K": "Finance", "L": "Real estate",
                "M": "Professional", "N": "Administrative", "O": "Public admin",
                "P": "Education", "Q": "Health", "R": "Arts", "S": "Other services",
                "T": "Households", "U": "Extraterritorial"}.get(k, k),
    T6["D_GE4"]["nace"][k]["n_main"], T6["FAT"]["nace"][k]["n_main"])
    for k in keep], fontsize=7)
ax.set_xlabel("OCC_MOB_JRNY share (%), median and IQR")
ax.set_title("A  NACE one-digit sectors, 2024 (sectors with >= 10 main-sample countries in both severities)")
ax.legend(handles=[Line2D([0], [0], color=BLUE, marker="o", lw=0, label="D_GE4"),
                   Line2D([0], [0], color=ORANGE, marker="s", lw=0, label="FAT")],
          loc="lower right", frameon=False)
ax.grid(axis="x", alpha=0.25, lw=0.5)
ax.set_xlim(0, 100)

for j, (dim, order, title) in enumerate([("sex", ["M", "F"], "B  Sex, 2024"),
                                         ("age", ["Y_LT25", "Y25-54", "Y_GE55"], "C  Age group, 2024")]):
    ax = fig.add_subplot(gs[1, j])
    xs = np.arange(len(order))
    for sev, off, col, mk in [("D_GE4", -0.12, BLUE, "o"), ("FAT", 0.12, ORANGE, "s")]:
        for i, k in enumerate(order):
            r = T6[sev][dim][k]
            if r["mob_median"] is None:
                continue
            ax.hlines(i + off, r["mob_q1"] * 100, r["mob_q3"] * 100, color=col, lw=1.3, alpha=0.55)
            ax.scatter(r["mob_median"] * 100, i + off, color=col, s=22, marker=mk, zorder=3)
            ax.text(r["mob_q3"] * 100 + 2, i + off, "n=%d" % r["n_main"],
                    va="center", fontsize=6.5, color=col)
    nm = {"M": "Male", "F": "Female", "Y_LT25": "<25", "Y25-54": "25-54", "Y_GE55": ">=55"}
    ax.set_yticks(xs)
    ax.set_yticklabels([nm[k] for k in order])
    ax.set_xlim(0, 138)
    ax.set_xlabel("OCC_MOB_JRNY share (%)")
    ax.set_title(title)
    ax.grid(axis="x", alpha=0.25, lw=0.5)
save(fig, "Figure5_subgroups")

nace_d = T6["D_GE4"]["nace"]
elig = sorted([k for k in nace_d if nace_d[k]["n_main"] >= 10],
              key=lambda k: -nace_d[k]["mob_median"])
chk(len(elig) >= 15, "nace eligible >= 15")
chk(T6["FAT"]["sex"]["F"]["n_main"] == 18, "FAT sex F n_main 18")

# ---------------------------------------------------------------- 说明与校验
captions = """# 阶段 2 图件说明（round-011 候选 1，hsw_ph3_01）

- Figure1_sample_flow：A 各年 valid 与 main 样本国家数（D_GE4 与 FAT），灰带为 2020 年 b 旗标年。B 各年 valid 国年 NSP 占 TOTAL 份额的中位与最大值，横线为 20% 主样本阈值。源数据 Figure1_source.csv。
- Figure2_composition_2024_2014：2024 与 2014 年主样本三个已指明类别份额中位与四分位（柱为三类合计主分母，白菱形为官方 TOTAL 分母中位）。源数据 Figure2_source.csv。
- Figure3_paired_diff：同国同年 FAT 减 D_GE4 的 OCC_MOB_JRNY 份额配对差（2024 与 2014 年 main_pair 国家），蓝为正、橙为负，虚线与注记为配对差中位。源数据 Figure3_source.csv。
- Figure4_paired_change：2014 至 2024 年同国 OCC_MOB_JRNY 份额配对变化（D_GE4 与 FAT），蓝为升、橙为降。源数据 Figure4_source.csv。
- Figure4_trajectory：2014–2024 年主样本 OCC_MOB_JRNY 份额中位与四分位（两类严重度），2020 年 b 旗标年单列为空心点。源数据 Figure4_trajectory_source.csv。
- Figure5_subgroups：2024 年分 NACE 一位行业（A 面板，仅显示两类严重度主样本国家数均不少于 10 的部门，标签 n 为 D_GE4/FAT 主样本国家数）、性别（B 面板）与年龄（C 面板）的 OCC_MOB_JRNY 份额中位与四分位。源数据 Figure5_source.csv。
"""
(OUT / "figure_captions.md").write_text(captions, encoding="utf-8")

verify = {
    "generated_by": "make_figures.py",
    "source": "results_stage2.json",
    "checks": CHECKS,
    "passed": all(c["ok"] for c in CHECKS),
    "files": sorted(p.name for p in OUT.glob("Figure*.*")),
}
(OUT / "verify_figures.json").write_text(json.dumps(verify, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
print("FIGURES", len(verify["files"]), "files;", len(CHECKS), "checks all ok:", verify["passed"])
