# 门禁核验 v0.2 — Eurostat ESAW 工位类型构成与严重度梯度（hsw_ph3_01）

- 日期：2026-12-25
- 对象：`Manuscript_draft_v0.2.md`（Journal of Safety Research 格式内部修订稿，回应门 B `对抗自审_v01.md` 主审 P0 四项、P1 五项与 P2 四项）
- 新建文件：`Manuscript_draft_v0.2.md`、`revise_v02_stats.py`、`results_v02_addendum.json`、`make_v02.py`、`make_v02_check.json`、`check_numbers_v02.py`、`Supplementary_Table_S1_2024_country_level.md`、`Supplementary_Table_S2_2014_country_level.md`、`Supplementary_Table_S3_full_subgroups_2024.md`、`Supplementary_Table_S4_threshold_bounds.md`、`Supplementary_Analysis_plan_20261225.md`（逐字复制阶段 2 `分析计划.md`）、`门禁核验_v0.2.md`。阶段 2 新建 `s7_rank_correction_v02.md` 与 `s7_rank_correction_v02.json`（未改 `results_stage2.json`）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字与引文断言 | `python check_numbers_v02.py` | FAILS 0，摘要 242 词（≤250），20 条文献、JSR 本刊自引 3 条，7 张表、5 条图注，阶段 2 主数字全部保留且与 `results_stage2.json` 一致，v0.2 新增数字与 `results_v02_addendum.json` 逐项一致 |
| 修订统计复算 | `python revise_v02_stats.py` | 断言 0 失败：国家层面分母秩相关 0.9947/0.9982/0.9977/0.9792。最坏情形边界 2024 D_GE4 23.56–24.35、FAT 56.00–59.38，2024 配对差保守界 +25.45 至 +29.08（19/22 下界为正），2014 +16.79 至 +18.24（17/18）。2014 小计数 Wilson 区间 CY 37.55–96.38、EE 23.10–66.82、LU 10.78–60.32。阈值 239 个有效 D_GE4 国年中位 NSP 0.24%（Q3 2.04%）、≤20% 占 92.9%、>20% 17 个国年。PL 排除 2014 配对差 +17.81 pp（CI 14.06–32.64，17/17，p<0.001）、FAT 变化 +6.35 pp（n=18，p=0.306） |
| 稿件生成断言 | `python make_v02.py` | 26 处定点替换全部唯一命中，0 失败。7 表、5 图注、摘要 242 词。旧表述“rank correlation 1.0”“accounted for a minority of recorded”“58.33% of fatal accidents occurred”已 0 残留。补充表 S1–S4 与分析计划文件齐备 |
| 中文写作规范 | `python _ops/scripts/writing_check.py`（v0.2 稿件与补充表 S1–S4 共 5 份） | 全部通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔无 |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0，可交付（口径清单 11 条已人工核对与阶段 2 及 addendum 一致） |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS，AI 率 44.9 low，无阻断项、无警告项（输出存 `_writing_gate_v02.txt`） |
| 质量门禁脚本 | `python _ops/scripts/paper_quality_gate.py 阶段3-Eurostat工位类型` | PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100 |

## 对门 B 意见的逐项落实

- P0-1 主份额表述：摘要、§4 首段与第 2 段、结论改为“主样本、三分类别分母内的国家中位份额”，并同时给出 reported-total 分母对照（2024 D_GE4 23.56% 与 FAT 56.00%），删除“58.33% of fatal accidents occurred”与“accounted for a majority of recorded fatal accidents”读法。
- P0-2 分母秩相关：§3.2、Table 2 注与 Table 7 S7 行改为国家层面 Spearman ρ 0.9947/0.9982/0.9977/0.9792。阶段 2 新建 `s7_rank_correction_v02.md` 注明原字段为三类别中位秩相关，未改原结果文件。
- P0-3 缺失信息边界：§2.3 补最坏情形分配方法与 Wilson/秩相关方法。§3.7 与 Table 7 S13 补 2024 与 2014 份额边界和配对差保守界。补充表 S4 Panel B 与 C 给全量。
- P0-4 PL 2014 FAT 异常：§2.2 预写保留理由，§3.1 与 §3.3、Table 3 注、Table 7 S9 行报出排除影响（2014 配对差 +17.81 pp、FAT 变化 +6.35 pp）。
- P1-1 国家层面全表：新增补充表 S1（2024）与 S2（2014），含计数、NSP、覆盖比、三类别份额、reported-total 份额、最坏情形上下界与 FAT Wilson 区间。
- P1-2 NSP 20% 阈值依据：§2.3 与 Table 7 注写明先验依据与 239 个有效国年的分布（中位 0.24%、Q3 2.04%、92.9% ≤20%、仅 17 个国年 >20%），并保留 10%、5% 与全有效样本敏感性。
- P1-3 小计数 Wilson 区间：§3.1 补 2014 三国区间，全部主样本国家区间见 S1/S2。
- P1-4 预指定与注册状态：§2.3 与 Limitations 改为“有日期分析计划（2026-12-25）在结局分析前拟定、作为补充材料、未公开注册”，补充材料加入 `Supplementary_Analysis_plan_20261225.md`。
- P1-5 大型亚组表：Table 6 缩为性别、年龄与两类严重度均至少 10 国的 12 个部门。全 22 部门表移至补充表 S3。
- P2-1 至 P2-4：压缩引言全球负担句。§2.1 补 ESAW wrkstat 变量代码、b/e 旗标与 residual 定义并与 NSP 分开报告。数据与文献日期沿用已核记录。

## 本轮未做 / 下一步

- STROBE 清单 v0.2（按 v0.2 改动的摘要、§2.1–§2.3、§3.1–§3.3、§3.6–§3.7、§4、Table 2/3/6/7、补充材料更新）
- 公开仓库同步 v0.2（含 v0.2 稿件、补充表 S1–S4、分析计划与门禁核验）
- 门 B 复评 v0.2（二厂商），随后按 Journal of Safety Research 双匿名要求排版、门 A 逐页目检、门 C、投稿前复核在投锁与投稿
- Eurostat Statistics Explained 站点 2026-12-23 至 2027-01-04 停机，Workstation 节原文与欧盟具体数值仍待恢复后补核
