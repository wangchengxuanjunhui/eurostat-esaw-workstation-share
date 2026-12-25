# 阶段 2 · 数据字典：Eurostat ESAW 工位类型构成与严重度梯度面板（2014–2024）

> 2026-12-25 ｜ round-011 候选 1 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat工位类型/_cache/hsw_ph3_01_NR_all.json`（Eurostat dissemination API 原始响应，只读）
> 脚本：`build_wrkstat_panel.py` → `wrkstat_panel.csv`（341 行 × 53 列）、`dict_meta.json`、`results_stage2_build.json`（400 项断言，0 失败）
> 亚组缓存：`fetch_subgroups_stage2.py` → `_cache/hsw_ph3_01_NR_nace_2014.json` 等 6 个文件、`subgroup_cache_manifest.json`（66 项断言，0 失败）

## 1. 数据来源与请求口径

- 数据集：Eurostat ESAW `hsw_ph3_01`，标题 "Accidents at work by sex, age, severity, NACE Rev. 2 activity and workstation"，API 更新时间 2026-10-21。
- 维度 9 个：`freq`（A 年度）、`wrkstat`（5 类工位类型）、`severity`（2 类：D_GE4 与 FAT）、`nace_r2`（主面板为单一取值 TOTAL）、`sex`（T）、`age`（TOTAL）、`unit`（NR 事故计数）、`geo`（34 个，含 3 个 EU 聚合码与 31 个国家）、`time`（2014–2024 共 11 年）。
- 31 个国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。EU27_2020、EU28、EU27_2007 三个聚合码排除在面板外，汇总值另存 `dict_meta.json`。
- 篇中变量 `wrkstat` 指事故发生时工位是否常设、是否偶发或移动以及是否在受雇出行途中，与 `wrkenv`（事故发生场所，hsw_ph3_02）、`deviation`（事故前偏差经过）、`modinj`（接触方式）、`bodypart`（伤害部位）是相互独立的变量，写作时不得混称。

## 2. 工位类型编码（wrkstat，5 类）

| 代码 | 英文名称 | 中文名称 | 是否主分母三已指明类别 | 短码 |
|---|---|---|---|---|
| USU_IN | Usual workstation or within the usual local unit of work | 常设工位或本单位内 | 是 | usu |
| OCC_MOB_JRNY | Occasional or mobile workstation or in a journey on behalf of the employer | 偶发或移动工位及受雇出行途中 | 是 | mob |
| OTH | Other | 其他 | 是 | oth |
| NSP | Not specified | 未指明 | 否，报告 NSP 占 TOTAL 份额 | 无 |
| TOTAL | Total | 官方上报合计 | 否，敏感性分母 | 无 |

- 主分母三已指明类别 = USU_IN 加 OCC_MOB_JRNY 加 OTH，字段短码 `usu`、`mob`、`oth`（如 `src_mob_ge4`、`share_mob_fat`、`n_usu_ge4`）。
- 官方定义提醒：`USU_IN` 为常设工位或本单位内，`OCC_MOB_JRNY` 为偶发或移动工位及受雇出行途中，`OTH` 为其他，`NSP` 为未指明。

## 3. 严重度编码（severity，2 类）

- `D_GE4`：事故后 4 个完整日历日及以上缺勤的非致死事故，字段后缀 `ge4`。
- `FAT`：致死事故（事故后 1 年内死亡），字段后缀 `fat`。
- 本数据集只含这两类严重度（阶段 1 核对 category 数 2）。

## 4. 口径定义

- 主分母 `sum3 = USU_IN + OCC_MOB_JRNY + OTH` 计数合计：`src_c = n_c / sum3`，字段 `src_{usu|mob|oth}_{ge4|fat}`，为本篇主口径（阶段 1 判 GO 时锁定，回应官方提示的 NSP 偏高会让 TOTAL 分母份额成为下限）。
- 敏感性分母 `TOTAL`（官方上报事故总数）：`share_c = n_c / TOTAL`，字段 `share_{usu|mob|oth}_{ge4|fat}`。
- `nsp_share = NSP / TOTAL`（四位小数，与阶段 1 一致），`cov = sum3 / TOTAL`，`resid = TOTAL - sum3 - NSP`。
- `valid`：该严重度 `TOTAL > 0` 且 `sum3 > 0`（份额才可定义）。
- 主样本：`main_ge4` / `main_fat` 等于 valid 且 `nsp_share <= 0.20`。
- 阈值敏感性：`nsp10_*` 等于 valid 且 `nsp_share <= 0.10`，`nsp05_*` 等于 valid 且 `nsp_share <= 0.05`。
- FAT 计数门槛：`fat_ge20` / `fat_ge10` 等于 valid_fat 且 FAT TOTAL ≥ 20 起 / ≥ 10 起，`main_fat_ge20` / `main_fat_ge10` 为主样本内的计数门槛稳健子集。
- 配对与共同面板：`main_pair` 等于 `main_ge4` 且 `main_fat`，`nsp10_pair`、`nsp05_pair` 同理。
- `flag_b_*` / `flag_e_*`：该严重度该国年任一 `wrkstat` 单元格带 b / e 旗标。`flag_b_pair` 为任一严重度带 b。旗标含义沿用 Eurostat：b 为时间序列断点，e 为估计值。全表旗标计数 b 365 个单元格、e 8 个，e 全部落在 EU 聚合码，国家层面只有 b。
- 主比较年：2014（数据集首年）与 2024（最新完整年），两年 `flag_b_pair` 均为 0。2015–2023 为描述序列，2020 年主年度轨迹单列或剔除。

## 5. 面板规模与样本计数

- 网格：31 国 × 11 年 = 341 个国年。`wrkstat_panel.csv` 341 行 × 53 列。
- `has_data` 为 0 的国年没有任何单元格，只有 UK 2019–2024 共 6 个国年。UK 2014–2018 全为 NSP 100%，因此不进 valid。
- 各年样本计数：

| 年份 | valid_ge4 | valid_fat | main_ge4 | main_fat | nsp10_ge4 | nsp10_fat | nsp05_ge4 | nsp05_fat | main_pair | main_fat_ge20 | flag_b_pair | 无数据 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2014 | 20 | 20 | 19 | 19 | 17 | 19 | 17 | 18 | 18 | 16 | 0 | 0 |
| 2015 | 20 | 20 | 19 | 18 | 18 | 18 | 18 | 17 | 18 | 15 | 0 | 0 |
| 2016 | 20 | 20 | 19 | 19 | 18 | 19 | 17 | 18 | 18 | 17 | 0 | 0 |
| 2017 | 21 | 20 | 19 | 17 | 18 | 16 | 18 | 15 | 17 | 14 | 3 | 0 |
| 2018 | 21 | 21 | 20 | 19 | 19 | 18 | 18 | 18 | 19 | 15 | 0 | 0 |
| 2019 | 22 | 22 | 20 | 19 | 19 | 18 | 18 | 17 | 19 | 15 | 1 | 1 |
| 2020 | 23 | 23 | 21 | 20 | 20 | 20 | 18 | 18 | 20 | 15 | 29 | 1 |
| 2021 | 23 | 23 | 21 | 21 | 20 | 20 | 18 | 18 | 21 | 16 | 0 | 1 |
| 2022 | 23 | 23 | 20 | 21 | 20 | 20 | 19 | 17 | 20 | 16 | 1 | 1 |
| 2023 | 23 | 23 | 22 | 21 | 22 | 21 | 20 | 19 | 21 | 17 | 2 | 1 |
| 2024 | 23 | 23 | 22 | 23 | 21 | 22 | 20 | 20 | 22 | 18 | 0 | 1 |

- 覆盖变化：2014 年 valid 20 国，11 国全为 NSP 100%（CH、DE、FI、IE、IS、IT、LT、MT、PT、SE、UK）。DE 自 2017 年起有非 NSP 单元格并在 2018 年进入 D_GE4 主样本，IS 自 2020 年起进入主样本，IT 自 2019 年起有非 NSP 单元格并在 2023 年进入主样本，UK 2014 至 2018 年全为 NSP 且 2019 年起无行。2024 年 valid 23 国，7 国全为 NSP 100%（CH、FI、IE、LT、MT、PT、SE），UK 无行。BE 在全部 11 年有效，SE 全部 11 年为全 NSP 不进 valid。与作业环境面板不同，BE 本文有效，SE 两者均不进 valid。
- 2024 年主样本与 NSP：D_GE4 主样本 22 国，排除 NO（NSP 占 TOTAL 85.41%），有效样本 NSP 份额中位 0.04%，最大 NO 85.41%。FAT 主样本 23 国，无国家超过 20%，有效样本 NSP 份额中位 0%，最大 18.84%。
- 2014 年主样本与 NSP：D_GE4 主样本 19 国，排除 NO（60.08%），有效样本 NSP 份额中位 0.27%。FAT 主样本 19 国，排除 FR（41.94%），有效样本 NSP 份额中位 0%。
- FAT 计数：2024 年有效 FAT TOTAL 中位 48 起、最小 4 起（LU）、最大 830 起（FR），主样本中低于 20 起 5 国（CY、EE、IS、LU、SI），低于 10 起 3 国（CY、IS、LU）。2014 年有效 FAT TOTAL 中位 48.5 起、最小 5 起（CY）、最大 589 起（FR），主样本中低于 20 起 3 国（CY、EE、LU），低于 10 起 1 国（CY）。D_GE4 计数最小 1,320 起（2024 年）与 1,613 起（2014 年），不存在小计数问题。
- b 旗标国年：2017 年 DE、FR、IT（两类均有），2019 年 ES（两类），2020 年 29 国年（两类各 29，覆盖当年除 FI、UK 外的全部国家），2022 年 FR（两类），2023 年 D_GE4 为 NO、FAT 为 EL 与 NO。2014、2015、2016、2018、2021 与 2024 年为 0。
- 2014 与 2024 主样本国家集合：D_GE4 2014 年 19 国（不含 NO），2024 年 22 国（在 2014 年 19 国基础上新增 DE、IS、IT，仍不含 NO）。FAT 2014 年 19 国（含 NO，不含 FR），2024 年 23 国（在 2014 年 19 国基础上新增 DE、FR、IS、IT，NO 仍在主样本）。2014 至 2024 两年都进主样本的国家：D_GE4 19 国，FAT 19 国（含 NO）。

## 6. 字段说明（wrkstat_panel.csv，53 列）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2014–2024 |
| has_data | 0/1 | 该国年是否有任何单元格 |
| flag_b_ge4 / flag_e_ge4 / flag_b_fat / flag_e_fat | 0/1 | 该严重度该国年任一单元格的 b / e 旗标 |
| flag_b_pair | 0/1 | 任一严重度带 b 旗标 |
| total_ge4 / total_fat | 数值 | 官方 TOTAL 计数 |
| sum3_ge4 / sum3_fat | 数值 | 三个已指明类别计数合计 |
| nsp_ge4 / nsp_fat | 数值 | NSP 计数 |
| resid_ge4 / resid_fat | 数值 | TOTAL - sum3 - NSP |
| n_usu_* / n_mob_* / n_oth_* | 数值 | 三个已指明类别计数 |
| nsp_share_* | 数值 | NSP / TOTAL |
| cov_* | 数值 | sum3 / TOTAL |
| valid_* | 0/1 | TOTAL > 0 且 sum3 > 0 |
| main_* | 0/1 | valid 且 NSP ≤ 20% |
| nsp10_* / nsp05_* | 0/1 | valid 且 NSP ≤ 10% / ≤ 5% |
| src_usu_* / src_mob_* / src_oth_* | 数值 | 主分母 sum3 份额 |
| share_usu_* / share_mob_* / share_oth_* | 数值 | 敏感性分母 TOTAL 份额 |
| main_pair / nsp10_pair / nsp05_pair | 0/1 | 双严重度在对应阈值下同时入样 |
| fat_ge20 / fat_ge10 | 0/1 | valid_fat 且 FAT TOTAL ≥ 20 / ≥ 10 起 |
| main_fat_ge20 / main_fat_ge10 | 0/1 | 主样本内 FAT TOTAL ≥ 20 / ≥ 10 起 |

## 7. 亚组缓存（供次要结局与敏感性使用）

- 由 `fetch_subgroups_stage2.py` 只读取数，共 6 个缓存，参数均为 `unit=NR`、`severity=D_GE4 与 FAT`，`freq=A`，时间分别 2014 与 2024 两年：

| 缓存文件 | 取数维度 | 字节 | 值单元格 | 说明 |
|---|---|---|---|---|
| hsw_ph3_01_NR_nace_2014.json | nace_r2 = A–U 加 UNK（22 个一位部门），sex=T，age=TOTAL | 92,735 | 7,480 | 分行业亚组，2014 |
| hsw_ph3_01_NR_nace_2024.json | 同上 | 84,626 | 6,820 | 分行业亚组，2024 |
| hsw_ph3_01_NR_sex_2014.json | sex = M 与 F，age=TOTAL，nace_r2=TOTAL | 12,946 | 680 | 性别亚组，2014 |
| hsw_ph3_01_NR_sex_2024.json | 同上 | 12,170 | 620 | 性别亚组，2024 |
| hsw_ph3_01_NR_age_2014.json | age = Y_LT25、Y25-54、Y_GE55，sex=T，nace_r2=TOTAL | 16,788 | 1,020 | 年龄亚组，2014 |
| hsw_ph3_01_NR_age_2024.json | 同上 | 15,664 | 930 | 年龄亚组，2024 |

- 每个缓存均含 34 个 geo 码（31 国加 3 个汇总码）、5 个 wrkstat、2 个 severity，维度与规模断言见 `subgroup_cache_manifest.json`（66 项，0 失败）。
- 亚组口径与主面板一致：主分母仍为 USU_IN 加 OCC_MOB_JRNY 加 OTH，按该亚组 NSP 占 TOTAL 不高于 20% 判定主样本。2024 年初步可用性：FAT 的性别与年龄亚组国家数少于总计口径（如女性 FAT 有效 18 国），小计数明显，分析时报告各亚组有效国家数并按计数门槛筛选。分部门 FAT 在 22 个一位部门中分布高度不均（采矿 B、金融 K、房地产 L 等不足 10 国，建筑 F 与运输仓储 H 各超过 20 国），正文只解读主样本国家数不少于 10 的部门。

## 8. 与阶段 1 的对账结论

- 400 项断言全部通过：341 行网格、31 国、11 年、逐年 b 旗标国家数与阶段 1 一致、2020 年 29 国年带 b 与 2014 与 2024 年为 0，三档 NSP 阈值（20%、10%、5%）下 2014 与 2024 的主样本国家集合、未报告或全 NSP 国家集合、mob 中位与四分位距、usu 与 oth 中位、FAT 计数低于 10 与低于 20 的国家名单、真实零值国家名单，配对差的 n、国家集合、中位差、IQR 与正负对数，2014 至 2024 配对变化的 n、国家集合、中位、IQR 与升降数，逐年主样本 n 与中位，FAT 计数门槛敏感性（10 与 20 起）的 n、中位、配对 n 与配对中位差，以及 FAT ge20 子集变化的中位与 IQR，均与 `stage1_wrkstat_check.json` 逐项相等。
- 阶段 1 简报与 JSON 无差异，本字典未改动阶段 1 任何文件。EU27_2020 汇总的 2024 年 D_GE4 `share_mob_spec` 22.10%（NSP 占 TOTAL 15.04%）、FAT 50.96%（NSP 11.38%），2014 年 18.77%（NSP 52.20%）与 39.51%（NSP 46.21%），与阶段 1 一致，已存 `dict_meta.json`。
