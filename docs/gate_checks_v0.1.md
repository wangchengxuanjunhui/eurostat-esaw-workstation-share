# 门禁核验 v0.1 — Eurostat ESAW 工位类型构成与严重度梯度（hsw_ph3_01）

- 日期：2026-12-25
- 对象：`Manuscript_draft_v0.1.md`（Journal of Safety Research 格式内部初稿，作者-年制引文，7 表 5 图注，20 条文献）
- 新建目录：`阶段3-Eurostat工位类型/`，含 `创新性评估.md`、`目标刊推荐.md`、`Manuscript_draft_v0.1.md`、`References_verified.md`、`Numbers_traceability.md`、`check_numbers_v01.py`、`bh_q_v01.py`、`bh_q_v01.json`、`figures/`（自阶段 2 复制 Figure1–5 与 Figure4_trajectory 的 PNG/TIF/源数据/图注/verify_figures.json/make_figures.py，并新建 `figure_sources.json` 登记图件来源）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字与引文断言 | `python check_numbers_v01.py` | FAILS 0，摘要 222 词（≤250），20 条文献、Journal of Safety Research 本刊自引 3 条（Räsänen 2022 / Rodríguez-Acosta 2025 / Scott 2022），7 张表、5 条图注，2024 主样本 22/23、2014 19/19、P1 +28.77 pp（CI 19.45–36.12，19/22）、S1 +17.00 pp、P2 +6.45 pp、P3 −0.68 pp、样本流与敏感性数字与 `results_stage2.json` 一致 |
| BH 校正 q | `python bh_q_v01.py` → `bh_q_v01.json` | 由阶段 2 `results_stage2.json` 的 Wilcoxon p 按三类别族内计算：2024 配对差 USU_IN/OCC q=0.000179、OTH 0.078731，2014 USU_IN 0.000588、OCC 0.002388、OTH 0.861304，D_GE4 变化三项均 0.687374，FAT 变化 OCC/USU 0.501207、OTH 0.678402，已写入表 3/4 注与 §2.3 |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.1.md` 及 4 份中文文档 | 全部通过，引号/破折号/分号/省略号 0（`创新性评估.md`、`References_verified.md`、`Numbers_traceability.md`、`目标刊推荐.md` 同检通过） |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.1.md` | FAIL 0 / WARN 0，可交付，口径清单 13 条（主样本 n=22/23、2014 n=19/19、合并 222/217 国年、bootstrap 2000、敏感性 S1–S12）与 `results_stage2.json` 一致 |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.1.md` | PASS，AI 率 44.0 low，防御性命中 1（limitations 合法边界表述，人工复核保留），AI 腔命中 0，无阻断项无警告项 |
| 参考文献验真 | `reference_verify`（19 条 DOI）＋ `paper_cite`（21 条 DOI BibTeX）＋ `paper_get`（数据集 DOI） | 14 VERIFIED、5 CHECK（输入 ASCII 转写缺变音符或题名简写，稿件用注册库全名全题名，paper_cite 一致）、0 NOT FOUND，Statistics Explained 官方网页索引库不收录，仅作定性引用 |
| 质量门禁脚本 | `python _ops/scripts/paper_quality_gate.py 阶段3-Eurostat工位类型` | 中间状态：创新性 40/40、学术性 30/30、论文质量 22/30、总分 92/100，唯一 FAIL 为「缺门 B 对抗审稿报告」，下一轮门 B 完成后复跑已转 PASS，`Quality_gate_report.md` 已更新。本次中间检查记录保留供追溯 |
| 目标刊格式 | 读取 ScienceDirect Journal of Safety Research Guide for Authors（2026-12-25） | 双匿名审稿（Title page 与匿名稿分文件）、Your Paper Your Way（初步格式与引用样式无严格要求但须一致）、GenAI 声明置于文献表前、Declaration of interest 两处、CRediT、投稿须披露相似数据/方法的在审或已发表论文并说明区别，详见 `目标刊推荐.md` |
| 阶段 2 对账 | `results_stage2.json` → `Numbers_traceability.md` | 未引入阶段 2 与阶段 1 之外的新数字（EU27 汇总来自阶段 1 `stage1_wrkstat_check.json` 的 `eu_aggregates.EU27_2020`），BH q 为对已有 Wilcoxon p 的确定性派生 |

## 本轮未做 / 下一步

- Gate B 对抗自审（deepseek-v4-pro 主审 + 至少一家不同厂商二厂商）与 v0.2 修订包
- STROBE 清单 v0.1、公开仓库与 v0.2_submission、按 Journal of Safety Research 双匿名格式排版（Title page 分文件）、Cover Letter、门 A 逐页目检、门 C 机械检查
- 质量门槛：`paper_quality_gate.py` 需在门 B 报告与 STROBE 落盘后运行并达到 PASS（创新性 ≥30/40、总分 ≥80）
- Eurostat Statistics Explained 站点本轮停机（Temporary service unavailability，2026-12-23 至 2027-01-04），Workstation 节原文与欧盟具体数值待站点恢复后补核，再定是否加入 v0.2 的 EU 对照

## 18:20 更新（门 B v0.1 完成）

- Gate B 对抗自审已完成（deepseek-v4-pro 主审与 zhipu glm-4-flash 二厂商均判 Major revision），记录见 `对抗自审_v01.md`，原始回复 `gateB_raw_reply.txt` 与 `gateB_second_vendor_raw.json`。主审 P0 四项、P1 五项、P2 四项，二厂商同向佐证。
- 关键核对：主审质疑的分母秩相关 1.0 经回查阶段 2 `analysis.py` L864 至 L872 为三类别中位数间的秩相关，按 `wrkstat_panel.csv` 国家层面重算主样本 OCC_MOB_JRNY 两分母 Spearman ρ 为 0.9947、0.9982、0.9977、0.9792，须在 v0.2 更正。
- `paper_quality_gate.py 阶段3-Eurostat工位类型` 复跑 PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100（原 92 分唯一 FAIL 为缺门 B 报告，已消除）。
