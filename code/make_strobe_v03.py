# -*- coding: utf-8 -*-
"""Generate STROBE_checklist_v0.3.md from v0.2 with v0.3 alignment.

Round-011 candidate 1: update the STROBE checklist for the v0.3 light
revision (four P2 items of Gate B re-review 对抗自审_v02.md) while keeping
all v0.2 anchor rows and statuses unchanged.
"""
import io
import json
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat工位类型"
src = os.path.join(STAGE3, "STROBE_checklist_v0.2.md")
out = os.path.join(STAGE3, "STROBE_checklist_v0.3.md")

text = io.open(src, encoding="utf-8").read()
log = []


def rep(old, new, tag):
    global text
    c = text.count(old)
    if c != 1:
        raise AssertionError(f"[{tag}] expected 1 occurrence, found {c}: {old[:120]}")
    text = text.replace(old, new, 1)
    log.append(tag)


# ---- Title and header ----
rep("# STROBE checklist · Eurostat ESAW workstation-type composition manuscript v0.2",
    "# STROBE checklist · Eurostat ESAW workstation-type composition manuscript v0.3",
    "title_v03")

rep("> 2026-12-25｜对应稿件 `Manuscript_draft_v0.2.md`（394 行，70,497 字节，7 表，5 图注，20 条文献，摘要 242 词）",
    "> 2026-12-25｜对应稿件 `Manuscript_draft_v0.3.md`（394 行，70,446 字符 / 71,009 字节，7 表，5 图注，20 条文献，摘要 242 词）",
    "header_v03")

lines = text.split("\n")


def find_row(rid):
    hits = [i for i, l in enumerate(lines) if l.startswith(f"| {rid} | ")]
    if len(hits) != 1:
        raise AssertionError(f"row {rid}: expected 1 line, found {len(hits)}")
    return hits[0]


def append_row(rid, add, tag):
    i = find_row(rid)
    l = lines[i]
    if not l.endswith(" |"):
        raise AssertionError(f"row {rid} unexpected ending: {l[-30:]}")
    lines[i] = l[:-2] + " " + add + " |"
    log.append(tag)


def replace_in_row(rid, old, new, tag):
    i = find_row(rid)
    l = lines[i]
    c = l.count(old)
    if c != 1:
        raise AssertionError(f"[{tag}] row {rid}: expected 1 occurrence, found {c}: {old[:100]}")
    lines[i] = l.replace(old, new, 1)
    log.append(tag)


# ---- 6a / 13b: P2-3 wording aligned with Table 1 "Not reporting or all NSP" column ----
append_row("6a",
           "L77 对 2014 年 11 国与 2024 年 7 国采用与 Table 1 Panel B 一致的新措辞 not reporting or had all workstation categories recorded as no information（the Not reporting or all NSP column of Table 1），名单不变（v0.3 P2-3）。",
           "6a_P2-3")

replace_in_row("13b",
               "2014 年 11 国全部类别为 NSP 100%（CH、DE、FI、IE、IS、IT、LT、MT、PT、SE、UK），2024 年 7 国（CH、FI、IE、LT、MT、PT、SE）（L77）。",
               "2014 年 11 国（CH、DE、FI、IE、IS、IT、LT、MT、PT、SE、UK）与 2024 年 7 国（CH、FI、IE、LT、MT、PT、SE）在 L77 写作 not reporting or had all workstation categories recorded as no information（Table 1 的 Not reporting or all NSP 列），名单与 v0.2 相同（v0.3 P2-3）。",
               "13b_P2-3_wording")

# ---- 12c / 13b / 14a / 14b / 16a / 16c: P2-2 reported fatal total denominator made explicit ----
append_row("12c",
           "L81 与 L95 的小计数国家比例及 Wilson 区间按 reported fatal total 分母给出，并明写该分母不同于主份额的三分类别分母（v0.3 P2-2）。",
           "12c_P2-2")

append_row("13b",
           "L81 与 L95 的小计数国家比例与 Wilson 区间按 reported fatal total 分母（v0.3 P2-2）。",
           "13b_P2-2")

append_row("14a",
           "L81 的 2014 年三国（CY、EE、LU）与 L95 的 2024 年五国（CY、EE、IS、LU、SI）小计数比例及 Wilson 区间均按 reported fatal total 分母给出，并明写其不同于主份额三分类别分母（v0.3 P2-2）。",
           "14a_P2-2")

append_row("14b",
           "L81 与 L95 的小计数国家比例与 Wilson 区间按 reported fatal total 分母（v0.3 P2-2）。",
           "14b_P2-2")

append_row("16a",
           "L81 的 2014 年三国与 L95 的 2024 年五国小计数比例及 Wilson 区间明确为 reported fatal total 分母（v0.3 P2-2）。",
           "16a_P2-2")

append_row("16c",
           "L81 与 L95 的小计数国家比例与 Wilson 区间为 reported fatal total 分母（v0.3 P2-2）。",
           "16c_P2-2")

# ---- 12b / 17: P2-1 sector J pointer to Supplementary Table S3 ----
append_row("12b",
           "§3.6 L107 写明部门 J（D_GE4 41.22%，n = 21）的 FAT 主样本仅 8 国，低于 Table 6 两类严重度各至少 10 国的门槛，故 J 仅列于补充表 S3 而非 Table 6（v0.3 P2-1）。",
           "12b_P2-1")

append_row("17",
           "§3.6 L107 写明部门 J（D_GE4 41.22%，n = 21）FAT 主样本仅 8 国，故仅在补充表 S3 而非 Table 6（v0.3 P2-1）。",
           "17_P2-1")

# ---- 16b: P2-4 Table 2 note rank-correlation correction ----
append_row("16b",
           "Table 2 注 L265 写明国家层面 Spearman 秩相关按国家计算。早期工作稿按类别中位数计算的数值未投稿、未发表，已被国家层面数值取代（v0.3 P2-4）。",
           "16b_P2-4")

text = "\n".join(lines)

# ---- Summary block update ----
old_summary = ("说明：34 个展开子项中 Reported 32、Partial 0、Pending 1、N/A 1。"
               "核对依据：`Manuscript_draft_v0.2.md` 394 行（70,497 字节，摘要 242 词，7 表，"
               "5 图注，20 条文献，正文表格与图注行号由 `verify_strobe_v02.py` 断言），"
               "Table 1 L192–228、Table 2 L230–265、Table 3 L267–278、Table 4 L280–291、"
               "Table 5 L293–309、Table 6 L311–345、Table 7 L347–366，Figure legends L372、"
               "L374、L376、L378、L380，References L167–186（20 条，含 STROBE 的 von Elm et al., 2007 "
               "与 3 条 Journal of Safety Research 本刊自引 Räsänen et al., 2022、Rodríguez-Acosta et al., 2025、"
               "Scott et al., 2022），`figures/`（Figure 1 至 5 各 600 dpi PNG 与 TIFF 与源数据 CSV、"
               "`figures/figure_captions.md`、`figures/figure_sources.json`、`figures/make_figures.py`、"
               "`figures/verify_figures.json` 27 项断言通过），补充表 "
               "`Supplementary_Table_S1_2024_country_level.md`（5,536 字节）、"
               "`Supplementary_Table_S2_2014_country_level.md`（4,835 字节）、"
               "`Supplementary_Table_S3_full_subgroups_2024.md`（3,428 字节）、"
               "`Supplementary_Table_S4_threshold_bounds.md`（2,260 字节）与 "
               "`Supplementary_Analysis_plan_20261225.md`（10,951 字节），阶段 2 "
               "`阶段2-Eurostat工位类型/`（`wrkstat_panel.csv` 341 行 × 53 列、`results_stage2.json` "
               "1,083 项断言、`results_stage2_build.json` 400 项断言、6 个亚组缓存、"
               "`s7_rank_correction_v02.md` 与 `.json`），`results_v02_addendum.json`（`revise_v02_stats.py` "
               "断言 0 失败），`check_numbers_v02.py` FAILS 0，`make_v02.py` 26 处替换断言 0 失败，"
               "`门禁核验_v0.2.md`（gate_text FAIL 0 与 WARN 0，writing-gate PASS AI 率 44.9 low，"
               "paper_quality_gate PASS 创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100）。"
               "本文件按 STROBE 官方编号 12 至 16 展开子项。")
new_summary = ("说明：34 个展开子项中 Reported 32、Partial 0、Pending 1、N/A 1。"
               "核对依据：`Manuscript_draft_v0.3.md` 394 行（70,446 字符 / 71,009 字节，摘要 242 词，7 表，"
               "5 图注，20 条文献，正文表格与图注行号由 `verify_strobe_v03.py` 断言），"
               "Table 1 L192–228、Table 2 L230–265、Table 3 L267–278、Table 4 L280–291、"
               "Table 5 L293–309、Table 6 L311–345、Table 7 L347–366，Figure legends L372、"
               "L374、L376、L378、L380，References L167–186（20 条，含 STROBE 的 von Elm et al., 2007 "
               "与 3 条 Journal of Safety Research 本刊自引 Räsänen et al., 2022、Rodríguez-Acosta et al., 2025、"
               "Scott et al., 2022），`figures/`（Figure 1 至 5 各 600 dpi PNG 与 TIFF 与源数据 CSV、"
               "`figures/figure_captions.md`、`figures/figure_sources.json`、`figures/make_figures.py`、"
               "`figures/verify_figures.json` 27 项断言通过），补充表 "
               "`Supplementary_Table_S1_2024_country_level.md`（5,536 字节）、"
               "`Supplementary_Table_S2_2014_country_level.md`（4,835 字节）、"
               "`Supplementary_Table_S3_full_subgroups_2024.md`（3,428 字节）、"
               "`Supplementary_Table_S4_threshold_bounds.md`（2,260 字节）与 "
               "`Supplementary_Analysis_plan_20261225.md`（10,951 字节），阶段 2 "
               "`阶段2-Eurostat工位类型/`（`wrkstat_panel.csv` 341 行 × 53 列、`results_stage2.json` "
               "1,083 项断言、`results_stage2_build.json` 400 项断言、6 个亚组缓存、"
               "`s7_rank_correction_v02.md` 与 `.json`），`results_v02_addendum.json`（`revise_v02_stats.py` "
               "断言 0 失败），`make_v03.py` 7 处替换断言 0 失败，`check_numbers_v03.py` FAILS 0，"
               "`门禁核验_v0.3.md`（gate_text FAIL 0 与 WARN 0，writing-gate PASS AI 率 45.0 low，"
               "paper_quality_gate PASS 创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100）。"
               "本文件按 STROBE 官方编号 12 至 16 展开子项。")
rep(old_summary, new_summary, "summary_v03")

# ---- Add v0.3 revision mapping section before 后续步骤 and update next steps ----
old_next = ("## 后续步骤\n\n"
            "- 公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-workstation-share 已同步 v0.2"
            "（2026-12-25 18:50 轮次，66 个文件 blob 一致，含 Manuscript v0.1 与 v0.2、STROBE v0.2、"
            "门禁核验 v0.1 与 v0.2、补充表 S1 至 S4、带日期分析计划、代码、结果、图件与数据缓存）。"
            "随后门 B 复评 v0.2（二厂商），按 Journal of Safety Research 双匿名排版，门 A 逐页目检，门 C，"
            "投稿前复核在投锁与投稿。")
new_next = ("## v0.3 修订在本清单的对应更新\n\n"
            "- 对应 `对抗自审_v02.md` 主审四项 P2：P2-1 部门 J 指向补充表 S3（12b、17）。"
            "P2-2 小计数国家比例与 Wilson 区间标明 reported fatal total 分母（12c、13b、14a、14b、16a、16c）。"
            "P2-3 L77 措辞与 Table 1 的 Not reporting or all NSP 列对齐（6a、13b）。"
            "P2-4 Table 2 注写明早期工作稿类别中位数秩相关未投稿未发表、已被国家层面数值取代（16b）。\n"
            "- 未改稿件正文、表 1 至表 7、图件、阶段 2 原数据与原结果、文献、补充表 S1 至 S4、"
            "公开仓库、投稿台账与投稿锁。\n\n"
            "## 后续步骤\n\n"
            "- STROBE_checklist_v0.3.md 已完成 v0.3 对齐（2026-12-25 本轮，34 子项 Reported 32、Pending 1、N/A 1，"
            "`verify_strobe_v03.py` 断言通过）。公开仓库已同步至 v0.2（2026-12-25 18:50 轮次，66 个文件 blob 一致，"
            "含 Manuscript v0.1 与 v0.2、STROBE v0.2、门禁核验 v0.1 与 v0.2、补充表 S1 至 S4、带日期分析计划、"
            "代码、结果、图件与数据缓存）。下一步按 Journal of Safety Research 双匿名要求排版（匿名稿 DOCX/PDF、"
            "Title page、Cover Letter 含同源披露与 P2-4 说明），同步公开仓库 v0.3，门 A 逐页目检，门 C，"
            "投稿前复核在投锁与投稿。")
rep(old_next, new_next, "next_steps_v03")

io.open(out, "w", encoding="utf-8", newline="\n").write(text)
info = {
    "source": "STROBE_checklist_v0.2.md",
    "output": "STROBE_checklist_v0.3.md",
    "replacements": len(log),
    "log": log,
    "status": "ok",
    "chars": len(text),
    "bytes": len(text.encode("utf-8")),
    "lines": len(text.splitlines()),
}
json.dump(info, io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "make_strobe_v03_check.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("OK", len(log), "edits;", info["chars"], "chars;", info["lines"], "lines")
for x in log:
    print(" -", x)
