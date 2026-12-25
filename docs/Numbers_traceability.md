# Numbers_traceability · 阶段3-Eurostat工位类型 Manuscript_draft_v0.1

> 生成：2026-12-25 ｜ 稿件：`Manuscript_draft_v0.1.md`（Journal of Safety Research 内部初稿）
> 数字来源：`阶段2-Eurostat工位类型/results_stage2.json`（1,083 项断言 0 失败）、`阶段2-Eurostat工位类型/wrkstat_panel.csv`（341 行 × 53 列）、`阶段1-Eurostat工位类型/stage1_wrkstat_check.json`（EU27 汇总）
> 校验脚本：`check_numbers_v01.py`（FAILS 0）、`bh_q_v01.py`（→ `bh_q_v01.json`）

## 1. 摘要与正文主数字

| 稿件位置 | 数字 | 来源字段 | 校验 |
|---|---|---|---|
| Abstract; §3.2 Table 2 | 2024 D_GE4 n=22，FAT n=23 | `table2_composition.2024.*.src.n_country_years` / `table1_sample_flow.counts_by_year.2024.main_ge4/main_fat` | check_numbers PASS |
| Abstract; §3.2 | 2024 D_GE4 OCC_MOB_JRNY 中位 23.56%（Q1 13.43，Q3 31.04，CI 15.02–26.59） | `table2_composition.2024.D_GE4.src.categories.OCC_MOB_JRNY`（median 0.2356，q1 0.1343，q3 0.3104，boot_ci [0.1502, 0.2659]） | PASS |
| Abstract; §3.2 | 2024 FAT OCC_MOB_JRNY 中位 58.33%（Q1 26.09，Q3 68.75，CI 36.00–62.16） | 同上 FAT（0.5833，0.2609，0.6875，[0.3600, 0.6216]） | PASS |
| Abstract; §3.3 | 2024 FAT−D_GE4 配对差中位 +28.77 pp（CI 19.45–36.12，19/22 为正，3 为负） | `table3_paired_diff.2024.by_cat.OCC_MOB_JRNY`（median 0.2877，boot_ci [0.1945, 0.3612]，n_pos 19，n_neg 3） | PASS |
| Abstract; §3.3 | 2014 配对差 +17.00 pp（17/18 为正，CI 13.98–29.63） | `table3_paired_diff.2014.by_cat.OCC_MOB_JRNY`（0.17，n_pos 17，n_neg 1，[0.1398, 0.2963]） | PASS |
| Abstract; §3.4 | 2014→2024 FAT 配对变化中位 +6.45 pp（CI −5.85 至 24.45） | `table4_paired_change.FAT.by_cat.OCC_MOB_JRNY`（0.0645，[-0.0585, 0.2445]，n_pos 12，n_neg 7） | PASS |
| Abstract; §3.4 | 2014→2024 D_GE4 配对变化中位 −0.68 pp（CI −1.36 至 2.99） | `table4_paired_change.D_GE4.by_cat.OCC_MOB_JRNY`（-0.0068，[-0.0136, 0.0299]，n_pos 9，n_neg 10） | PASS |

## 2. 表 1 样本流与完整度

| 数字 | 来源 |
|---|---|
| 341 国年（31 国 × 11 年），UK 2019 年起无行（6 国年） | `table1_sample_flow.grid`（country_years 341，countries 31，years 11），`counts_by_year.*.no_data` 合计 6 |
| 逐年 valid/main/nsp10/nsp05/main_pair/fat_ge20/flag_b_pair/no_data | `table1_sample_flow.counts_by_year.<year>`（含 main_fat_ge20，2014 16、2024 18 等） |
| 2014 与 2024 国家名单、排除与未报告名单 | `table1_sample_flow.sample_2014_2024`（D_GE4/FAT 各 5 个名单）与国家名单 JSON（2014 main 19 国、2024 main 22/23 国，2024 main_fat_ge20 18 国） |
| valid/main 覆盖比与 NSP 份额（valid D_GE4 n=239 国家 23，中位 99.76%，FAT n=238，中位 100.00%，main D_GE4 n=222 中位 99.85%，最大 NSP 19.08% FR 2024，main FAT n=217 中位 100.00%，最大 18.84% DE 2024） | `table1_sample_flow.completeness.valid_all/main_all`，`table1_sample_flow.by_year.<year>.D_GE4/FAT` |
| 覆盖比 ≥0.95 占比 84.10%（valid D_GE4）与 81.93%（valid FAT）→ 低于 0.95 占 15.90%/18.07% | `table1_sample_flow.completeness.valid_all`（1 − 0.8410，1 − 0.8193） |
| 2020 年 flag_b_pair=29，非 2020 共 7 国年 | `table1_sample_flow.counts_by_year.2020.flag_b_pair`，`table7_sensitivity.s4_flag_b_exclusion.other_than_2020`（7 项） |
| FAT 小计数：2024 中位 48.0（4–830），<20 五国，<10 三国，2014 中位 45.0（5–280），<20 三国，<10 一国，2014 PL 0/263 | `table1_sample_flow.fat_small_counts.2014/2024`，`table1_sample_flow.sample_2014_2024`，§表 3 注 |
| 2014 年 11 国全 NSP、2024 年 7 国全 NSP | `table1_sample_flow.sample_2014_2024.*.not_reporting_or_all_nsp` |

## 3. 表 2 构成与表 3 配对差

| 稿件数字 | 来源字段 |
|---|---|
| 2024/2014 各类别中位、Q1–Q3、bootstrap CI、最低/最高国家（USU_IN、OCC_MOB_JRNY、OTH） | `table2_composition.<year>.<severity>.src.categories.<cat>`（median/q1/q3/boot_ci/min/min_country/max/max_country） |
| 2024 D_GE4 极值 CZ 4.98、IT 5.07、LU 43.68、EL 41.59、AT 41.09，FAT 极值 HR 4.35、CZ 10.00、BE 12.80、EL 90.91、LU 75.00、HU 70.90，2014 极值 AT 4.03、EL 40.96、PL 0.00、CY 80.00 | `table2_composition.2024.D_GE4.src.categories.OCC_MOB_JRNY.by_country`、`.2024.FAT...by_country`、`.2014.*`（stage 1 简报 §4 交叉核对） |
| 官方 TOTAL 分母敏感性中位与 Q1–Q3（2024 D_GE4 23.56%、FAT 56.00%，2014 D_GE4 18.65%、FAT 40.00%） | `table2_composition.<year>.<severity>.share.categories.OCC_MOB_JRNY` |
| 合并主样本构成（D_GE4 222 国年 22 国，FAT 217 国年 23 国，中位与 CI） | `table2_composition.pooled_main_2014_2024.<severity>.src` |
| 表 3 2014/2024 各类别中位差、Q1–Q3、正负计数、bootstrap CI、Wilcoxon p、符号翻转置换 p（中位/均值）、符号检验 p | `table3_paired_diff.<year>.by_cat.<cat>`（median/q1/q3/n_pos/n_neg/n_zero/boot_ci/wilcoxon.p/signflip_perm_mean.p/signflip_perm_median.p/sign_test_p） |
| 2024 负值国家 BE −2.20、CY −3.86、HR −8.12，2014 PL −28.16 | `table3_paired_diff.2024.by_cat.OCC_MOB_JRNY.per_country`、`.2014...per_country.PL` |
| 合并非 2020 主配对：190 国年、22 国、中位 +21.50、CI 12.34–29.62、Wilcoxon p<0.001 | `table3_paired_diff.pooled_non_b_country_mean`（n_country_years 190、n_countries 22、tests.OCC_MOB_JRNY.median 0.215、boot_ci [0.1234, 0.2962]、wilcoxon.p 5.3e-05） |
| 2024 FAT<20 五国份额与 Wilson 区间 | `table3_paired_diff.fat_small_count_wilson.2024`（CY/EE/IS/LU/SI） |
| 2014/2024 FAT≥20 配对差 +31.24（n=17，15 正 2 负）与 +16.18（n=15，14 正 1 负） | `table7_sensitivity.s3_fat_count_thresholds.main_fat_ge20`，结果.md 表 7 S3 |
| BH q 值（Wilcoxon p，三类别族内） | `bh_q_v01.py` 从 `results_stage2.json` 的 `wilcoxon.p` 计算，写入 `bh_q_v01.json`（2024 USU_IN/OCC q=0.000179，OTH 0.078731，2014 USU_IN 0.000588，OCC 0.002388，OTH 0.861304，D_GE4 change 三项均 0.687374，FAT change OCC/USU 0.501207，OTH 0.678402） |

## 4. 表 4 配对变化、表 5 年度轨迹、表 6 亚组、表 7 敏感性

| 稿件数字 | 来源字段 |
|---|---|
| 表 4 六行（D_GE4/FAT × 三类别）中位变化、IQR、升/降/不变、CI、三种 p | `table4_paired_change.<severity>.by_cat.<cat>`（median/q1/q3/n_pos/n_neg/n_zero/boot_ci/wilcoxon.p/signflip_perm_median.p/sign_test_p） |
| 表 4 注 FAT≥20 子集变化 +7.78（15 国，10 升 5 降，p=0.100） | `table7_sensitivity.s3_fat_count_thresholds.main_fat_ge20.change_FAT` |
| 表 5 年度中位与 n、b 旗标 | `table5_trajectory.years.<year>.D_GE4/FAT`（median/q1/q3/n）与 `counts_by_year.<year>.flag_b_pair` |
| 年度中位范围 D_GE4 20.77–23.56，FAT 39.64–58.33 | 同表 5 逐年值 |
| EU27_2020 汇总 2014/2024 数值与 NSP（18.77%/52.20%、22.10%/15.04%、39.51%/46.21%、50.96%/11.38%） | `阶段1-Eurostat工位类型/stage1_wrkstat_check.json` → `eu_aggregates.EU27_2020.<year>.<severity>._share_mob_spec/_nsp_share_total` |
| 表 6 NACE A–U/UNK、性别、年龄 2024 亚组 n、中位、Q1–Q3 | `table6_subgroups.2024.D_GE4/FAT.nace/sex/age.<group>`（n_effective/n_main/median/q1/q3） |
| 表 6 注 FAT≥10 国家部门列表（A,C,D,E,F,G,H,I,M,N,O,P,Q） | `table6_subgroups` 与 `结果.md` §6 |

## 5. 表 7 敏感性

| 项目 | 来源字段 |
|---|---|
| S1 TOTAL 分母 2024 +27.91、2014 +17.07，变化 FAT +6.25、D_GE4 −0.65 | `table7_sensitivity.s1_total_denominator` 及 `结果.md` §7.1 |
| S2 NSP 10%/5% 样本数与中位、配对差 +28.77 | `table7_sensitivity.s2_nsp_thresholds` |
| S3 FAT≥20 / ≥10 中位、配对差、变化 | `table7_sensitivity.s3_fat_count_thresholds` |
| S4 b 旗标剔除（190 国年 22 国，+21.50，p<0.001，2020 29 国年，非 2020 7 国年） | `table7_sensitivity.s4_flag_b_exclusion` |
| S5 固定 19 国面板：2024 D_GE4 中位 23.86，配对差 n=18 +28.77 | `table7_sensitivity.s5_fixed_common_panel` |
| S6 剔除 DE/IT/IS：D_GE4 n=19 中位 23.86，配对差 +28.34 | `table7_sensitivity.s6_new_reporting_exclusion` |
| S7 分母秩相关 1.0（两年两严重度） | `table7_sensitivity.s7_rank_correlation_denominators` |
| S8 方向一致（2014 +17.00 vs 2024 +28.77） | `table7_sensitivity.s8_year_direction_consistency` |
| S9 剔除 PL：2014 配对差 +17.81（n=17，p<0.001），FAT 变化 +6.35（n=18，p=0.306） | `table7_sensitivity.s9_pl_zero_exclusion` |
| S10 加入被排除国家：2014 D_GE4 21.22，配对 +17.00（n=20），2024 D_GE4 23.26，配对 +28.34（n=23） | `table7_sensitivity.s10_include_nsp_excluded` |
| S11 亚组阈值稳定性 | `table7_sensitivity.s11_subgroup_stability` |
| S12 计数加权：2024 均值 +31.18（CI 21.17–38.05），等权均值 +25.36，等权中位 +28.77，2014 加权 +26.94（CI −1.68–43.09） | `table7_sensitivity.s12_count_weighted_paired_diff` |

## 6. 口径与未引入的新数字说明

- 稿件未引入 `results_stage2.json`、`wrkstat_panel.csv` 与 `stage1_wrkstat_check.json` 之外的新数字。BH q 为按分析计划第 3 节对阶段 2 已有的 Wilcoxon p 施加 Benjamini–Hochberg 校正的结果（脚本 `bh_q_v01.py`，写入 `bh_q_v01.json`），属确定性派生值。
- 稿件对 Eurostat Statistics Explained 只作定性引用（Workstation 节、欧盟合计与 5 个 NACE 部门、未指明比例提示），未引用其具体欧盟数值。原因：阶段 1 简报记录该站 2026-12-23 至 2027-01-04 服务停机（Temporary service unavailability）无法重取原文，须在站点恢复后补核原文与具体数值，再决定 v0.2 是否加入 EU 对照。
- 稿件中的因果性/风险性表述已收敛为描述性：不写因果、不把工位构成份额写成个体致死风险或暴露风险（见 `质量标准.md` 与阶段 2 分析计划第 7 节）。
- 阶段 2 分析计划第 3 节预指定的配对差/配对变化族内 BH q 在阶段 2 `results_stage2.json` 中无字段，本阶段由 `bh_q_v01.py` 从已有 Wilcoxon p 补算并在 Table 3/4 注与 §2.3 写明，未改动阶段 2 文件。


## 7. v0.2 新增数字（2026-12-25，回应门 B P0/P1）

| 稿件位置 | 数字 | 来源字段 | 校验 |
|---|---|---|---|
| §3.2、Table 2 注、Table 7 S7 | 国家层面两分母 Spearman ρ：2014 D_GE4 0.9947（n=19）、2014 FAT 0.9982（n=19）、2024 D_GE4 0.9977（n=22）、2024 FAT 0.9792（n=23） | results_v02_addendum.json rank_correlation_country_level | check_numbers_v02 PASS |
| §3.7、Table 7 S13、S4 Panel B | 最坏情形份额边界：2024 D_GE4 23.56–24.35，FAT 56.00–59.38，2014 D_GE4 18.65–24.40，FAT 40.00–40.00 | results_v02_addendum.json worst_case_bounds | PASS |
| §3.7、Table 7 S13、S4 Panel C | 配对差保守界：2024 +25.45 至 +29.08（CI 11.46–33.99 与 21.46–36.74，19/22 下界为正），2014 +16.79 至 +18.24（CI 10.17–28.74 与 15.20–30.05，17/18） | worst_case_bounds.*.paired | PASS |
| §3.1、S1/S2 | 2014 小计数 FAT Wilson 95% 区间：CY 4/5 80.00%（37.55–96.38），EE 7/16 43.75%（23.10–66.82），LU 3/10 30.00%（10.78–60.32） | results_v02_addendum.json wilson_fat.2014 | PASS |
| §2.2、§3.1、§3.3、Table 3 注、Table 7 S9 | PL 2014 FAT 0/263 保留理由与排除影响：2014 配对差 +17.81 pp（CI 14.06–32.64，17/17 为正，Wilcoxon p<0.001），2014–2024 FAT 变化 +6.35 pp（n=18，p=0.306） | results_v02_addendum.json pl_2014，原值来自阶段 2 table7_sensitivity.s9_pl_zero_exclusion | PASS |
| §2.3、Table 7 注、S4 Panel A | NSP 20% 阈值依据：239 个有效 D_GE4 国年中位 0.24%（Q1 0.00，Q3 2.04），≤20% 222 个（92.9%），>20% 17 个，≤5% 201 个，≤10% 212 个，全 NSP 96 个 | results_v02_addendum.json threshold_summary | PASS |
| §4、摘要 | reported-total 分母对照：2024 D_GE4 23.56%，FAT 56.00%（Q1 24.00，Q3 65.05） | 阶段 2 table2_composition.2024.*.total_denominator | PASS |
| 补充表 S1、S2 | 2024 主样本 22/23 国、2014 主样本 19/19 国逐国计数、NSP、覆盖比、三类别份额、reported-total 份额、最坏情形上下界与 FAT Wilson 区间 | wrkstat_panel.csv（同行字段）与 results_v02_addendum.json | revise_v02_stats.py 断言 PASS |
| 补充表 S3 | 全 22 部门、性别与年龄 2024 OCC_MOB_JRNY 份额（由 v0.1 Table 6 原样移入） | 阶段 2 table6_subgroups（与 v0.1 Table 6 逐项相同） | check_numbers_v02 PASS |
| 补充表 S4 | 阈值分布、最坏情形边界、分母秩相关、PL 排除影响汇总 | results_v02_addendum.json | PASS |

- v0.2 新数字全部由 revise_v02_stats.py 从阶段 2 wrkstat_panel.csv 与 results_stage2.json 确定性计算，落盘 results_v02_addendum.json。未改动阶段 2 原数据与原结果文件。阶段 2 s7 字段的更正说明另见 阶段2-Eurostat工位类型/s7_rank_correction_v02.md。
