# 门 B 对抗自审记录（round-011 候选 1 · Eurostat ESAW 工位类型 hsw_ph3_01 · 稿件 v0.1）

- 审稿模型：deepseek-v4-pro（temperature 0.2，max_tokens 24000，prompt 19331 tokens，completion 7535 tokens，其中 reasoning 6622）与二厂商 zhipu glm-4-flash（multi_model_ask.py，max_tokens 4000）
- 调用脚本：run_gateB.py，主审原始回复 gateB_raw_reply.txt（4483 字符），二厂商原始回复 gateB_second_vendor_raw.json（3419 字节），提示词 gateB_prompt.txt（64496 字符），用量元数据 gateB_meta.json
- 审稿对象：Manuscript_draft_v0.1.md（Journal of Safety Research 格式初稿，未改正文）

## 结论

主审 Verdict = Major revision。四问回答：贡献一句话为国家层面同国配对的 Eurostat ESAW 工位类型构成按严重度比较，该描述性主张被表内数据支持，但仅在分类类别分母与选定国年条件下成立。相对最笨基准（国家份额平表或官方 EU 汇总）增加了同国 FAT 减 D_GE4 配对差、2014 至 2024 配对变化、多项敏感性分析与亚组梯度，但增量中等，未建模报告异质性、未调整部门或性别构成、未与 EU 汇总作正式基准对照。结论总体克制，未写因果或政策主张，但摘要与讨论中 58.33% of fatal accidents 类表述须更紧绑定分类类别分母与 NSP 限制。审稿人认为 Journal of Safety Research 会送审，审稿人将要求严格处理未指明与缺失、国家层面数据可知度、完美秩相关等数值声明与分母限制表述。

二厂商 glm-4-flash 同样判 Major revision。四问认为贡献被数据支持、较平表基准更强但缺最简基准直接对照、结论未越界、期刊会送审。其二厂商 P0 三项为补最简基准直接对照、澄清生态学性质与生态学谬误、扩展局限并纳入 2020 断序列旗标与国家报告差异。其中生态学定位与 2020 旗标在现稿 §1、§2.1、Limitations 已有交代，意见较泛化，仅作与主审同向的佐证，以主审为主。

## P0（投稿前必须修）

1. 主份额表述须绑定国家中位、三分类类别分母与 NSP 不高于 20% 的主样本。现稿摘要已写 median share 与分类类别分母，但讨论 §4 首段写 58.33% of fatal accidents occurred at occasional or mobile workstations 与 §4 第二段写 accounted for a majority of recorded fatal accidents，读起来像全部报告事故的比例。须逐句改为 2024 年主样本分类类别内部份额的国家中位，并同时给出 reported total 分母对照。
2. 分母秩相关 1.0 的声明须更正。主审指出该值不能由公式保证且可疑。本轮回查阶段 2 `analysis.py` 第 864 至 872 行发现阶段 2 的 s7_rank_correlation_denominators 实际是对三个类别中位数（USU_IN、OCC_MOB_JRNY、OTH）计算的 Spearman，不是国家层面排序。用 `wrkstat_panel.csv` 按国家直接重算主样本 OCC_MOB_JRNY 两种分母的 Spearman ρ：2014 年 D_GE4 0.9947（n=19）、2014 年 FAT 0.9982（n=19）、2024 年 D_GE4 0.9977（n=22）、2024 年 FAT 0.9792（n=23）。须在 v0.2 更正 §3.2、Table 2 注与 Table 7 的 S7 行，并在阶段 2 重算该字段后注明原字段为类别中位秩相关。
3. 补未指明与残差的缺失信息边界分析。现稿只做分母、NSP 阈值与致死计数阈值敏感性，未把 NSP 或残差未知按最坏情形分配给 OCC_MOB_JRNY 与 USU_IN 后重算份额中位数与配对差。须补最坏情形上下界分析，例如 NSP 全归 OCC_MOB_JRNY 为上界、全归 USU_IN 为下界，并处理残差未知，重算主份额中位数与 2024 年配对差。
4. 处理 2014 年波兰 FAT 的 0% OCC_MOB_JRNY 与 100% OTH 异常。Table 1 注与正文已说明其为唯一真实零值且 0/263，Table 7 的 S9 给出排除 PL 后 2014 年配对差 +17.81 pp（n=17），但结果正文只提了 S9 数值的一部分且主分析仍纳入 PL。须在 §3 报出该影响统计量或在主样本按预先规则剔除并说明取舍。

## P1（应当修）

1. 补国家层面 2014 与 2024 年工位类型份额全表或附表，便于核对报告质量与异质性。现稿只有中位数、四分位与极值。
2. 明确 NSP 不高于 20% 为主阈值的依据。现稿已有 10% 与 5% 阈值敏感性，但 20% 主阈值与 4 位小数比较的规则显得任意，须写明依据并补阈值敏感性曲线或多阈值并列。
3. 对所有小致死计数国家给出 Wilson 二项 95% 区间。现稿只在正文给 2024 年 5 个少于 20 起 FAT 国家（CY、EE、IS、LU、SI）的 Wilson 区间，须扩展为国家层面全表的小计数区间。
4. 澄清分析计划的预指定状态。§2.3 写 specified in the analysis plan before the analysis，Limitations 写 not pre-registered，须明确未注册并把有日期的分析计划作为补充材料，或统一改写措辞。
5. 将大型亚组表 Table 6 移至补充材料，或只报告预先指定且样本量足够的部门与亚组。现表 6 含部门、性别与年龄共多行，若干单元格样本量很小。

## P2（可选）

1. 压缩引言首段全球疾病负担句（Takala 等 2023），该句与工位分类分析关系不大。
2. 在方法中写清 ESAW 变量代码与版本，以及断序列旗标与其他旗标的定义。
3. 核对未来日期文献与数据获取日期（稿件写数据检索日 2026-12-25），逐条对书目记录。
4. 把残差份额与 NSP 分开报告并说明两者区别与来源。

## Top 3 修订动作

1. 将全部主结果改写为国家中位份额、三分类类别分母与 NSP 不高于 20% 主样本的表述，并在讨论报告 reported total 分母对照。
2. 补缺失信息最坏情形边界分析，并补国家层面 2014 与 2024 年份额全表。
3. 核实并更正分母秩相关 1.0 的声明（按国家重算为 0.9792 至 0.9982），并报出 PL 2014 年 FAT 异常的影响统计。

## 对 v0.2 的处理意见

v0.1 的主设计（三分类类别合计主分母、NSP 不高于 20% 主样本、P1 至 P3 与 S1 至 S12 敏感性）已在阶段 2 固定，本轮不改阶段 2 原数据与稿件正文。v0.2 须逐项正面回应 P0 四项：改写主份额表述、更正并重算分母秩相关、补 NSP 与残差最坏情形边界、报出 PL 2014 FAT 影响统计并决定取舍。P1 五项中，国家层面份额表、小计数 Wilson 区间与补充分析计划可随 v0.2 一并补齐。同时二厂商与主审同向判 Major revision，四问均已得到回答。下一步为 v0.2 修订包、STROBE 清单 v0.2、公开仓库与 Journal of Safety Research 双匿名排版。
