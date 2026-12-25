# 目标刊推荐 · round-011 候选 1（Eurostat ESAW 工位类型构成与严重度梯度）

> 日期：2026-12-25 ｜ 依据：`00_运行手册.md` 第六节选刊规则（录取率优先 > 周期 > 门槛 > 版面费，领域优先安全工程/安全科学，SCI/SSCI/E&HCI 与中文核心均可，ESCI-only 不投，同刊在投未决不再追加新稿，每篇补 2–3 条本刊自引）
> 事实源：`期刊登记表.md`（2026-12-24 核）+ ScienceDirect Journal of Safety Research Guide for Authors（2026-12-25 读取）

## 一、首选：Journal of Safety Research（Elsevier，ISSN 0022-4375）

- 收录库与分区：SCIE，新锐 2026 工程技术 2 区（PEOH 小类 1 区），非 Top，JCR 分区待核，IF 4.3（2025），来源：期刊登记表 2026-12-24 核（Elsevier 官网 Insights 2026-12-24）。
- 费用与周期：订阅制，不收 APC（¥0），官网 Insights（2026-12-24）：初审 2 天、评审后决定 51 天、投稿到录用 217 天、录用到上线 11 天。
- 核对结果（2026-12-25）：Journal of Safety Research 当前无本流水线在投稿件（`投稿台账.md` 与 `_ops/submission-locks.json` 无该刊记录），不与其他在审稿冲突，领域为安全科学（职业安全、事故分析），与本文主题对口。
- Guide for Authors 要点（2026-12-25 读取 https://www.sciencedirect.com/journal/journal-of-safety-research/publish/guide-for-authors）：
  1. 双匿名审稿（double anonymized review）：投稿须分文件上传 Title page（含作者、单位、致谢、Declaration of Interest 与通讯地址）与匿名稿（正文含文献、图表、致谢均不得含身份信息）。
  2. Your Paper Your Way：初次投稿可用单个 PDF 或 Word 文件、格式与引用样式无严格要求但须一致，接收后再按定稿格式整理。
  3. 须有 Abstract、Keywords、Introduction、Materials and Methods、Results、Conclusions、Artwork and Tables with Captions，图表置于正文相关处、题注紧随图表。
  4. Declaration of interest 须在 Title page 与投稿系统两处声明（无则写 Declarations of interest: none）。
  5. 生成式 AI 使用须在稿件首次投稿时加声明段（置于参考文献前），说明工具、用途与作者责任，无使用则不需要。
  6. Submission declaration：作者须披露以相似方法或数据发表或在投的论文，引用并说明本文与它们的区别（与本流水线多篇 ESAW 在审稿的同源披露要求一致，cover letter 与正文引言须写清 `wrkstat` 与 `wrkenv`、`deviation`、`modinj`、`bodypart`、`isco08` 等的区别）。
  7. 数据与报告：STROBE 随附，数据可得性写明 Eurostat 数据源与公开仓库链接。
- 本刊自引：3 条（Räsänen et al. 2022, J Safety Res 82:28–37，Rodríguez-Acosta et al. 2025, J Safety Res 93:354–364，Scott et al. 2022, J Safety Res 83:323–328），均经 `reference_verify` 与 `paper_cite` 核实，满足 2–3 条。

## 二、备选：Process Safety and Environmental Protection（IChemE / Elsevier）

- 收录库与分区：SCIE，JCR Q1（ENGINEERING, CHEMICAL 30/183，ENGINEERING, ENVIRONMENTAL 16/88，2025 JCR），中科院新锐 2026 2 区（环境科学与生态学），是 TOP，IF 7.9，来源：期刊登记表 2026-12-24 核（LetPub 2026-12 + ScienceDirect OA 页 2026-12-24）。
- 费用与周期：OA APC $3,850，订阅路径不收，录用率 66%，约 8.0 个月（LetPub 2026-12）。
- 评价：录取率偏高、安全工程相关，但本文是职业事故构成描述性研究，过程安全/环境工程 scope 距离较远，若首选退稿再评估是否转投。

## 三、保底：International Archives of Occupational and Environmental Health（Springer）或《中国安全生产科学技术》

- International Archives of Occupational and Environmental Health：SCIE，JCR Q2 待核（记录 160/443，二手），中科院 3 区（2025，二手），非 Top，IF 2.7（2026 记录，待官网复核），订阅制不收 APC（Hybrid，OA 可选），周期待核，来源：期刊登记表 2026-12-08（部分已核，二手）。职业健康类期刊，按 2026-12-24 规则作备选。
- 《中国安全生产科学技术》：北大核心 + CSCD + 中国科技核心 + RCCSE A+，中文刊无分区，版面费约 ¥2,700–3,000/篇（发表记网友 2023–2024，录用后一次性收取，撤稿 500 元/篇，官网 2026-06-22），约 1 个月录用（网友 2024-11），来源：期刊登记表 2026-12-24 核。中文保底，须另写中文稿并改口径。

## 四、明确避开

- Industrial Health：同刊在投多篇（IH-2026-0558-OA、0569-OA、0572-OA、0575-OA、0580-OA、0588-OA、0589-OA、0590-OA、0591-OA、0592-OA、0593-OA 等）均未出决定，按规则不再追加新稿。
- Safety Science：SAFETY-D-26-05713（Eurostat 作业环境稿）2026-12-25 在审，同刊在投未决不再追加新稿，且本篇与 05713 同属 ESAW Phase III 编码，若转投该刊也构成同源集中风险。

## 五、当前判断

- 首选 Journal of Safety Research，理由：安全科学领域对口、订阅免费、初审快，虽然投稿到录用中位 217 天偏慢，但 2026-12-24 规则允许对口的低费用刊接受 6–12 个月周期，尚无本刊在投稿，符合“同刊在投未决不再追加”。
- 风险：同数据源 ESAW 系列在审稿多（Industrial Health 11 篇、Safety Science 1 篇），投稿须在 Title page 与 Cover Letter 按 JSR Submission declaration 披露同源在审论文并说明本文变量 `wrkstat` 的独立贡献与区别，匿名稿引言已写清与 `wrkenv`、deviation、contact mode、body part、occupation 等维度的区别。
