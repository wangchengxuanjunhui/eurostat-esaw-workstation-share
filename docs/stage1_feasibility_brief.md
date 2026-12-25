# Eurostat ESAW 工位类型构成与严重度梯度：阶段 1 正式查新与可行性简报（round-011 候选 1）

> 日期：2026-12-25 ｜ 性质：阶段 1 正式查新与数据可行性核查
> 数据依据：同目录 `stage1_wrkstat_check.py`、`stage1_wrkstat_check.json`、`_cache/hsw_ph3_01_NR_all.json`（Eurostat API 只读取数，unit=NR，sex=T，age=TOTAL，nace_r2=TOTAL，severity=D_GE4 与 FAT，time 2014 至 2024 全量 11 年，未改任何稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC、PubMed、arXiv）与 Eurostat Statistics Explained 读取记录，2026-12-25

## 1. 检索式与覆盖

- 检索式 A：`Eurostat ESAW workstation type occupational accidents fatal non-fatal European countries`，arXiv、Crossref 返回 10 条，Semantic Scholar 限流，OpenAlex 抓取失败。
- 检索式 B：`workstation workplace type workplace location severity fatal occupational injuries Europe comparison`，arXiv、OpenAlex、Crossref、Europe PMC 返回 10 条，Semantic Scholar 限流。
- 检索式 C：`ESAW accidents at work workstation "usual workplace" OR "mobile" OR "occasional" Eurostat`，arXiv、OpenAlex、Crossref、PubMed 返回 10 条，Semantic Scholar 限流。
- 检索式 D：`occupational accident place of accident workstation type commuting accident fatal severity comparison countries`，arXiv、OpenAlex、Crossref、Europe PMC 返回 10 条，Semantic Scholar 限流。
- 检索式 E：`fatal non-fatal occupational accident ratio Europe Eurostat ESAW country comparison severity`，arXiv、Crossref、Europe PMC 返回 10 条，OpenAlex 与 Semantic Scholar 限流。
- 检索式 F：`work-related travel road traffic accident journey on behalf of employer occupational injury severity share`，arXiv、Crossref 返回 10 条，OpenAlex 与 Semantic Scholar 限流。
- 检索缺口如实记录：Semantic Scholar 六组检索全部限流未返回，OpenAlex 两组限流或抓取失败，Google Scholar、arXiv 独立检索与 CNKI 本轮未跑，写作阶段补检，不在方法中宣称全库穷尽。
- 官方统计产品核对：Eurostat Statistics Explained 文章《Accidents at work - statistics on causes and circumstances》（round-011 雷达当日读取记录：页面标注 15/12/2026，数据取 2025 年 11 月，Planned update 2027-01-21）已有 Workstation 一节，给出欧盟 2023 年合计口径的工位类型分布，并以 Table 1 呈现 EU 非致死与致死事故按工位类型与 5 个选定 NACE 部门，以 Figure 1 呈现按性别与部门的 EU 合计。本轮再次访问时该站返回服务公告 Temporary service unavailability（2026-12-23 至 2027-01-04），无法重取原文，以上口径以 round-011 读取记录为准，写作前须再核。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Accidents at work - statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances)（Eurostat Statistics Explained，round-011 记录，2023 年数据） | 给出 EU 合计 2023 年工位类型分布，Table 1 为 EU 非致死与致死按工位类型与 5 个 NACE 部门，Figure 1 为按性别与部门的 EU 合计，并提示未指明比例偏高会压低份额 | 只有 EU 合计与 5 个部门示例，不做国家层面构成分布、国家间离散度、同国致死减非致死配对差，也不做 2014 至 2024 同国配对变化 |
| [Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe](https://doi.org/10.31306/s.62.3.5)（Coelho 2020，Sigurnost，OpenAlex/Crossref 核） | 用 Eurostat 2014 年致死与非致死事故做国家层面社会、文化与劳动条件决定因素相关分析 | 分析对象是国家宏观条件，不是工位类型构成 |
| [European Countries Social and Working Conditions Association with Fatal and Non-fatal Occupational Accidents](https://doi.org/10.1007/978-3-319-60525-8_10)（Coelho 2017，AISC） | 同上思路的会议版 | 不含工位类型维度 |
| [Risk Profiling from the European Statistics on Accidents at Work (ESAW) Accidents Databases: A Case Study in Construction Sites](https://doi.org/10.3390/ijerph16234748)（Lombardi 等 2019，IJERPH，OpenAlex/Crossref/Europe PMC 核，PMID 31783585） | 开发基于 ESAW 数据库的描述矩阵与聚类风险画像方法，验证案例为建筑业触电致死 | 方法学与单行业画像，不做工位类型跨国构成与严重度配对 |
| [Fatal occupational accidents in the Nordic countries 2003 – 2008](https://doi.org/10.6027/tn2011-501)（Gústafsson 与 Tómasson 2011，TemaNord） | 北欧四国致死职业事故描述 | 地区限定，非 ESAW 全欧工位类型构成与严重度配对 |
| [Fatal occupational accidents in Sweden](https://doi.org/10.1016/0001-4575(80)90017-2)（Jarl 1980，Accident Analysis & Prevention） | 瑞典致死职业事故 | 单国早期描述 |
| [Work-related injuries resulting in death in Chile: a cross-sectional study on 2014 and 2015 registries](https://doi.org/10.1136/bmjopen-2017-020393)（Bachelet 2018，BMJ Open） | 智利 2014 与 2015 致死工伤登记横断面 | 单国死亡登记，非欧洲工位类型比较 |
| [Work-related road traffic crashes: emergence of new modes of personal journey. Analysis based on data from a register of road traffic crashes](https://doi.org/10.1101/2024.04.04.24305326)（Fort 等 2024，medRxiv） | 法国道路交通事故登记中的工作相关出行（通勤与执行工作任务）事故，关注个人移动设备新模式 | 道路事故登记与单国，不做 ESAW 工位类型构成与同国致死配对差 |
| [Reducing Urban Speed Limits Decreases Work-Related Traffic Injury Severity: Evidence from Santiago, Chile](https://arxiv.org/abs/2408.00687)（Graells-Garrido 等 2024，arXiv） | 圣地亚哥工作相关交通伤害严重度与限速政策 | 城市交通政策评估，单国，不涉 ESAW 工位编码 |
| [Working conditions and occupational accidents: focus on indicators of non-standard work arrangements in Belgium and Europe](https://biblio.ugent.be/publication/8538983)（Alali 2017，根特大学学位论文） | 比利时与欧洲非标准用工与职业事故 | 关注用工安排，不涉工位类型构成 |
| [Accidents at work 2004](http://www.doria.fi/handle/10024/160858)（芬兰官方统计出版物，Doria） | 芬兰 2004 年工作事故与上下班事故统计 | 单国年度统计，不涉跨国构成比较 |

## 3. 查新判定

- 直接同题未检出：六组检索式在 OpenAlex、Crossref、PubMed、Europe PMC、arXiv 可返回范围内均未检出以 ESAW 工位类型（workstation，`wrkstat`）行政数据做多国、致死与非致死双口径构成比较的同行评议论文。
- 官方产品为 EU 合计口径且只看 5 个部门：Statistics Explained 只给 EU 合计 2023 年构成与 5 个 NACE 部门示例，没有 19 至 23 个报告国的国家层面构成分布、国家间离散度、同国致死减非致死的配对谱差，也没有 2014 至 2024 年同国配对变化。该条目同时说明未指明比例偏高会让份额成为下限，本篇把 NSP 份额与完整报告子集列为必报项。
- 与在投论文的区分：本流水线在投 ESAW 系列稿中，0592 用 Phase III `deviation`（事故发生前偏差经过），0599 用 `modinj`（接触方式），0596 用 `bodypart`（伤害部位），05713（Safety Science 在审 SAFETY-D-26-05713）用 `wrkenv`（事故发生的作业环境场所），0594 用 ISCO 职业，0590 企业规模，0593 缺勤时长，0589 总体率趋同，0600 行业构成，0602 伤害类型，0591 年龄梯度。本篇变量为 `wrkstat`（工位类型：常设工位或本单位内 / 偶发或移动工位及受雇出行途中 / 其他 / 未指明），数据集为 `hsw_ph3_01`，与作业环境（物理场所类别）在问卷题目与编码定义上相互独立，引言须正面写出 workstation 与 working environment、deviation 的区别。
- 新颖性缺口定位：现有研究只到 EU 合计与单国描述，缺少国家层面工位类型构成份额的跨国分布、同国致死与非致死配对谱差（偶发或移动工位及受雇出行途中在致死端份额抬高）、以及 2014 至 2024 年同国配对变化。本轮数据核查另发现报告国完整度差异本身是实质信息：2014 至 2024 年间有 7 至 11 个欧洲国家全未按工位类型填报（全部记为 NSP），德国 2018 年、冰岛 2020 年、意大利 2023 年才开始报告，EU 汇总的 NSP 份额由 2014 年 52.2% 降至 2024 年 15.0%，因此 EU 合计时间序列受报告国构成变化污染，同国配对分析是本篇不可替代的增量。
- 官方定义提醒：workstation（`wrkstat`）不是事故场所（`wrkenv`）。`USU_IN` 为常设工位或本单位内，`OCC_MOB_JRNY` 为偶发或移动工位及受雇出行途中，`OTH` 为其他，`NSP` 为未指明。写作不得把工位类型与作业环境混称。

## 4. 数据实测结果与口径风险

数据源：Eurostat `hsw_ph3_01`，label 为 Accidents at work by sex, age, severity, NACE Rev. 2 activity and workstation，更新日期 2026-10-21。维度为 freq、wrkstat（5 类：TOTAL、NSP、USU_IN、OCC_MOB_JRNY、OTH）、severity（12 类，本核查取 D_GE4 与 FAT）、nace_r2（本核查取 TOTAL 即全行业）、sex（T）、age（TOTAL）、unit（NR）、geo（31 个欧洲国家加 EU27_2020、EU27_2007、EU28 三个汇总代码）、time（2014 至 2024 共 11 年）。旗标只有 b 与 e 两类，国家层面只有 b 旗标，e 在汇总或估计单元格。

- **关键修正（相对 round-011 雷达的 4 类合计分母）**：雷达把 OCC_MOB_JRNY 份额为 0 的国家当作零值，本轮逐国核对发现它们实为未报告。2024 年 7 国（CH、FI、IE、LT、MT、PT、SE）全部类别均为 NSP 100%，NO 的 NSP 占 85.41%，2014 年 11 国（CH、DE、FI、IE、IS、IT、LT、MT、PT、SE、UK）全部为 NSP 100%，另有 NO 在 D_GE4 的 NSP 占 60%、FR 在 FAT 的 NSP 占 23% 超门槛。4 类合计分母下这些国家被记成 OCC_MOB_JRNY 份额 0，会严重稀释中位数。主分析改用三个已指明类别（USU_IN 加 OCC_MOB_JRNY 加 OTH）为分母，按 NSP 占 TOTAL 不高于 20% 筛报告国家。筛后 2014 年 D_GE4 与 FAT 各 19 国，2024 年 D_GE4 22 国、FAT 23 国。报告国家中的真实零值只有 2014 年 FAT 的 PL（0/263）。DE 自 2018 年起报告，IS 自 2020 年起报告，IT 自 2023 年起报告，UK 2014 至 2018 全为 NSP 且 2019 年起无行，NO 长期 NSP 偏高。
- **样本与国家数（NSP 不高于 20% 主样本）**：2014 年 D_GE4 19 国、FAT 19 国，2024 年 D_GE4 22 国、FAT 23 国。2014 年主样本含 FR 非致死但不含 FR 致死，含 NO 致死但不含 NO 非致死，不含 DE、IT、IS、UK。2024 年含 DE、IT、IS，不含 NO 非致死，不含 UK 与 7 个全 NSP 国家。
- **2024 年主值（三个已指明类别分母，国家中位份额）**：D_GE4 为 OCC_MOB_JRNY 23.56%（IQR 13.43 至 31.04，n=22）、USU_IN 73.91%。FAT 为 OCC_MOB_JRNY 58.33%（IQR 26.09 至 68.75，n=23）、USU_IN 40.00%。2024 年非致死端国家最高为 LU 43.7%（总计数 5,846）、EL 41.6%、AT 41.1%、BG 39.6%、DE 31.7%，最低为 IT 5.1%、CZ 5.0%、SI 11.8%、HR 12.5%、SK 12.7%。致死端最高为 EL 90.9%（总计数 55）、LU 75.0%（4）、HU 70.9%（79）、PL 70.0%（250）、DE 69.3%（361），最低为 CY 20.0%（5）、IS 20.0%（5）、BE 12.8%（40）、CZ 10.0%（70）、HR 4.3%（48）。
- **2014 年对照（主样本）**：D_GE4 为 OCC_MOB_JRNY 21.36%（IQR 13.45 至 28.16，n=19），FAT 为 40.00%（IQR 27.08 至 57.14，n=19）。致死端最高 CY 80.0%（5）、HU 69.1%、ES 66.4%，最低 PL 0.0%、NO 1.6%、AT 4.8%。
- **2024 年同国年 FAT 减 D_GE4 配对差（两边均满足 NSP 不高于 20%，22 对）**：OCC_MOB_JRNY 中位差 +28.77 个百分点，19 对为正、3 对为负（BE −2.20、CY −3.86、HR −8.12 个百分点）。2014 年同口径 18 对，中位差 +17.00 个百分点，17 对为正、1 对为负（PL −28.16，因 2014 年 FAT 为 0）。FAT 总计数不少于 20 起的稳健子集：2024 年 17 对，中位差 +31.24 个百分点（15 正 2 负），FAT 国家中位 59.69%（n=18）。2014 年 15 对，中位差 +16.18 个百分点（14 正 1 负），FAT 国家中位 37.57%（n=16）。
- **2014 至 2024 同国配对变化（两年均满足 NSP 不高于 20% 且报告）**：D_GE4 19 国，OCC_MOB_JRNY 份额中位变化 −0.68 个百分点（IQR −1.56 至 +3.73，9 升 10 降），基本稳定。FAT 19 国，中位变化 +6.45 个百分点（IQR −9.23 至 +30.83，12 升 7 降）。FAT 两年总计数均不少于 20 起的 15 国子集，中位变化 +7.78 个百分点（10 升 5 降）。个体变化极端：AT 非致死 4.03% 升至 41.09%、致死 4.76% 升至 65.05%，PL 致死 0% 升至 70.00%，HR 致死 52.00% 降至 4.35%。这些变化与 2020 年全欧 b 旗标同时出现，不能直接当作行为变化，须结合编码实践变动处理。
- **逐年主样本描述（NSP 不高于 20%，国家中位 OCC_MOB_JRNY 份额，括号为 n）**：D_GE4 2014 至 2024 依次为 21.36(19)、21.48(19)、20.77(19)、22.82(19)、22.83(20)、23.07(20)、23.17(21)、22.32(21)、22.03(20)、22.66(22)、23.56(22)。FAT 2014 至 2024 依次为 40.00(19)、39.64(18)、51.50(19)、44.77(17)、41.85(19)、48.72(19)、47.62(20)、53.53(21)、45.00(21)、45.45(21)、58.33(23)。FAT 国家间离散度大，逐年中位在 39.6% 至 58.3% 间波动。
- **EU27_2020 汇总对照**：2024 年 D_GE4 的 OCC_MOB_JRNY 已指明口径份额为 22.10%，NSP 占 TOTAL 的 15.04%，FAT 为 50.96%，NSP 占 11.38%。2014 年为 18.77%（NSP 52.20%）与 39.51%（NSP 46.21%）。EU 汇总 NSP 由约 50% 降至 11% 至 15%，主因 DE（2018 年起）、IS（2020 年起）、IT（2023 年起）加入报告，故 EU 汇总的时间对比受报告国构成变化影响，不能替代同国配对分析。
- **旗标**：b 旗标共 365 个单元格，e 共 8 个。b 旗标集中在 2020 年（D_GE4 与 FAT 各 29 个国年），其余为 2017 年 DE、FR、IT，2019 年 ES，2022 年 FR，2023 年 NO（两类）与 EL（致死），2014、2015、2016、2018、2021、2024 年为 0。2020 年全欧 b 旗标须在趋势分析中单列或剔除。
- **致死端计数与完整度门槛敏感性**：2024 年主样本 FAT 国家总计数中位 48 起，最小 LU 4 起，低于 20 起的国家为 CY 5、EE 14、IS 5、LU 4、SI 13 共 5 国。2014 年中位 45 起，低于 20 起为 CY 5、EE 16、LU 10 共 3 国。NSP 门槛改 10% 时 2024 年 D_GE4 21 国中位 23.86%、FAT 22 国中位 54.17%，配对 20 对中位差 +28.77 个百分点。改 5% 时 D_GE4 20 国中位 23.56%、FAT 20 国中位 58.85%，配对 20 对中位差 +28.77 个百分点。2014 至 2024 配对变化中位在三种门槛下 FAT 均为 +6.45 个百分点，D_GE4 为 −0.68 个百分点，方向与量级稳定。
- **口径风险**：① 报告国仅 19 至 23 国且覆盖面随时间扩展，DE、IT、IS 后期加入，NO 长期高 NSP，UK 退出，跨国比较须限定报告国并披露名单。② 2020 年 b 旗标覆盖全部国家年，须单列或剔除。③ AT、PL、HR 等国十年间出现与编码实践变动同时发生的极端跳跃，趋势结论须按国家逐一核对并保守表述。④ 实质类别只有 3 个（OTH 份额很小），信息量有限，须靠国家异质性、同国配对差、行业梯度与十年配对变化撑起。⑤ 官方 Statistics Explained 只给 EU 合计与 5 个部门，且本轮网站服务停机无法重读原文，写作前须再核。⑥ 与 0592 偏差经过、0599 接触方式、05713 作业环境同属 Phase III 编码，审稿可能视为同源切片，须在引言写明工位类型与场所、偏离类型的编码差异。⑦ 生态描述性研究，不能推到个体层面。⑧ 致死端小国计数少，须报计数门槛敏感性。

## 5. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计口径且只看 5 个部门，本篇在报告国层面的构成分布、国家间离散度、同国致死减非致死配对差与 2014 至 2024 配对变化有明确增量空间，且本轮核清了零值国家实为未报告的编码事实，这一修正本身就是方法贡献。增量仍属同数据源结局构成维度的新切片且报告国样本偏小（19 至 23 国），须按探索性描述定位并在引言、方法与限制中正面区分偏差经过、接触方式、作业环境三篇在投稿。进入阶段 2 建 `阶段2-Eurostat工位类型/`，数据字典与分析计划须写入以下约束：主分母用三个已指明类别（USU_IN 加 OCC_MOB_JRNY 加 OTH），全量报告 NSP 占 TOTAL 份额与未报告国家名单，官方 TOTAL 分母为敏感性。主样本为 TOTAL 存在且大于零、已指明三类合计大于零且 NSP 占 TOTAL 不高于 20% 的国家，另报 NSP 不高于 10% 与 5% 的敏感性以及 FAT 总计数不少于 20 起的稳健子集。主比较年 2014 与 2024，2015 至 2023 为描述序列，2020 年因 b 旗标单列或剔除。预指定主结局为 2024 年 FAT 减 D_GE4 的 OCC_MOB_JRNY 份额配对差与 2014 至 2024 年共同报告国的配对变化，次要结局为 USU_IN 份额、国家排序与离散度、2024 年分 NACE 行业梯度与性别、年龄亚组。同国年配对用 bootstrap 与配对检验且按国家整群，不做因果推断。目标刊按 2026-12-24 选刊规则三档：首选 Journal of Safety Research（SCIE，新锐 2026 工程技术 2 区、PEOH 小类 1 区，非 Top，JCR 分区待核，IF 4.3（2025），订阅制不收 APC，官网 2026-12-24 初审 2 天、投稿到录用约 217 天，来源：期刊登记表 2026-12-24 核），备选 Process Safety and Environmental Protection（SCIE，JCR Q1（2025），新锐 2026 2 区 TOP，IF 7.9，录用率 66%，约 8 个月，订阅无 APC，来源：期刊登记表 2026-12-24 核），保底 International Archives of Occupational and Environmental Health（SCIE，JCR Q2 待核，中科院 3 区，IF 2.7 待核，订阅无 APC，来源：期刊登记表 2026-12-08 部分已核）或中文安全工程核心《中国安全生产科学技术》（北大核心加 CSCD 加科技核心加 RCCSE A+，版面费约 ¥2,700 至 3,000，来源：期刊登记表 2026-12-24 核）。避开在投未决刊 Industrial Health 与 Safety Science。写作时须补 2 至 3 条目标期刊本刊自引并经 DOI 核验。

## 6. 下一步

阶段 2：建 `阶段2-Eurostat工位类型/`，落数据字典（hsw_ph3_01 维度、31 国代码与汇总代码、wrkstat 五类定义、b 与 e 旗标、报告国判定与样本流）与分析计划（主表 4 至 6 张、图 4 幅、敏感性清单与预指定结局），复用本轮缓存 `_cache/hsw_ph3_01_NR_all.json` 不再重复拉全量原始数据，并按需拉取 2024 年分 NACE 行业与性别、年龄亚组缓存。另须在阶段 2 前或期间复核 Statistics Explained 的 Workstation 原文（2027-01-04 后站点恢复）与补齐 Google Scholar、Semantic Scholar 查新。
