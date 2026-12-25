# 阶段 2 字段 s7_rank_correlation_denominators 更正说明（v0.2 轮次，2026-12-25）

- 涉及字段：`results_stage2.json` → `table7_sensitivity.s7_rank_correlation_denominators`
- 原值：`{"2014_D_GE4": 1.0, "2014_FAT": 1.0, "2024_D_GE4": 1.0, "2024_FAT": 1.0}`
- 更正后（按 `wrkstat_panel.csv` 国家层面重算，主样本 OCC_MOB_JRNY 的分类类别分母份额与 reported-total 分母份额的 Spearman 秩相关）：
  - 2014 D_GE4：0.9947（n = 19）
  - 2014 FAT：0.9982（n = 19）
  - 2024 D_GE4：0.9977（n = 22）
  - 2024 FAT：0.9792（n = 23）
- 原字段含义说明：回查 `analysis.py` 第 864 至 872 行，原字段对三个类别的中位数（USU_IN、OCC_MOB_JRNY、OTH）计算 Spearman，不是国家层面排序，故不能表述为国家层面两分母秩相关为 1.0。门 B 对抗自审（`阶段3-Eurostat工位类型/对抗自审_v01.md` P0-2）已指出该问题。
- 重算脚本：`阶段3-Eurostat工位类型/revise_v02_stats.py`，结果落盘 `阶段3-Eurostat工位类型/results_v02_addendum.json`（键 `rank_correlation_country_level`）与本目录 `s7_rank_correction_v02.json`。
- 处置：未改动 `results_stage2.json` 原文件与阶段 2 其他结果，原字段保留供追溯。v0.2 稿件 §3.2、Table 2 注与 Table 7 S7 行已改用国家层面重算值，并注明原字段为类别中位秩相关。
