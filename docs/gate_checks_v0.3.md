# 门禁核验 v0.3 — Eurostat ESAW 工位类型构成与严重度梯度（hsw_ph3_01）

- 日期：2026-12-25
- 对象：`Manuscript_draft_v0.3.md`（Journal of Safety Research 格式内部修订稿，回应门 B 复评 `对抗自审_v02.md` 主审四项新增 P2）
- 新建文件：`Manuscript_draft_v0.3.md`、`make_v03.py`、`make_v03_check.json`、`check_numbers_v03.py`、`门禁核验_v0.3.md`，日志 `writing_check_v0.3.txt`、`gate_text_v0.3.txt`、`_writing_gate_v03.txt`

| 检查 | 命令 | 结果 |
|---|---|---|
| 修订生成断言 | `python make_v03.py` | 7 处定点替换全部唯一命中，0 失败：header_v03、footer_v03、P2-3 Table 1 措辞、P2-2 §3.1、P2-2 §3.3、P2-1 J 指向 S3、P2-4 Table 2 注，v0.2 原稿保留未改，394 行行号不变 |
| 数字与引文断言 | `python check_numbers_v03.py` | FAILS 0，摘要 242 词（≤250），20 条文献、JSR 本刊自引 3 条，7 张表、5 条图注，继承 v0.2 全部数字断言（阶段 2 JSON、addendum、最坏情形边界、PL 排除、Wilson、阈值、Table 6/7、补充表 S1–S4）并新增 8 条 P2 断言（表 1 措辞、两处 reported fatal total 分母句、J 的 FAT n=8 与 S3 指向、秩相关更正说明、旧措辞 0 残留） |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.3.md` | 通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔无，rc 0 |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.3.md` | FAIL 0 / WARN 0，可交付（口径清单人工核对：主样本 D_GE4 n=22、FAT n=23，2014 各 n=19，主配对 n=22 与 2014 n=18，全部与 v0.2 一致） |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.3.md` | PASS，AI 率 45.0 low，防御性命中 1（非阻断），AI 腔命中 0，无阻断项、无警告项 |
| 质量门禁脚本 | `python _ops/scripts/paper_quality_gate.py 阶段3-Eurostat工位类型` | PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100 |

## 对门 B 复评四项新增 P2 的落实

- P2-1 部门 J 指向补充表：§3.6 在 J（D_GE4 41.22%，n = 21）所在句后增写一句，说明 J 的 FAT 主样本仅 8 国，低于 Table 6 两类严重度各至少 10 国的门槛，故 J 出现在补充表 S3 而非 Table 6。Table 6 与补充表 S3 数值未改。
- P2-2 小计数致死 Wilson 区间分母：§3.1 2014 三国（CY 80.00%、EE 43.75%、LU 30.00%）与 §3.3 2024 五国（CY 20.00%、EE 50.00%、IS 20.00%、LU 75.00%、SI 30.77%）两处结果叙述均写明为 reported fatal total denominator 的份额与 Wilson 区间，并说明与主份额三分类别分母不同，S1/S2 的 Wilson 区间亦为该分母。
- P2-3 措辞对齐 Table 1：§3.1 的 Country-years in which all categories were recorded as no information 改为 Country-years that were not reporting or had all workstation categories recorded as no information (the Not reporting or all NSP column of Table 1)，与 Table 1 Panel B 列名一致。
- P2-4 分母秩相关更正说明：Table 2 注补写国家层面 Spearman 秩相关按国家计算，早期工作稿按类别中位数计算的值未投稿、未发表，已被本稿国家层面数值取代（v0.1 未投稿，无需发表更正声明）。

## 本轮未做 / 下一步

- STROBE 清单 v0.3（按 v0.3 的 §3.1、§3.3、§3.6 与 Table 2 注更新行内引文与文字）
- 按 Journal of Safety Research 双匿名要求排版：匿名稿 DOCX/PDF、Title page、Cover Letter（含同源披露与 P2-4 说明），随后门 A 逐页目检、门 C、投稿前复核在投锁与投稿
- Eurostat Statistics Explained 站点 2026-12-23 至 2027-01-04 停机，Workstation 节原文与欧盟具体数值仍待恢复后补核
