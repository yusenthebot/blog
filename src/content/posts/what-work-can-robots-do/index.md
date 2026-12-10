---
title: "机器人能做哪些工作：拆解 Anthropic 的暴露度与成本模型"
description: "拆解 Anthropic 报告《What work can robots do?》：按环境控制分级的 E0 至 E3 暴露度指标、与 LLM 叠加后的 81% 覆盖结构、手部操作与规划推理的瓶颈拆分，以及能力覆盖 34% 工时但具备成本竞争力仅占 0.3% 的全周期成本模型。"
date: 2026-12-10
series: notes
tags: [机器人, 具身智能, Anthropic, 自动化, 劳动力市场, 灵巧操作]
cover: ./cover.jpg
coverAlt: 基于 Zeno Design 排印体系绘制的 Anthropic 机器人能力暴露度、落地阻碍与成本对比综合统计图
platforms: []
links:
  - label: "Legate-Yang and Massenkoff (2026). What work can robots do? (Anthropic Research)."
    url: https://www.anthropic.com/research/what-work-can-robots-do
    note: 官方研究页面
  - label: "Legate-Yang and Massenkoff (2026). What work can robots do? (Full PDF)."
    url: https://assets.claude.com/401a473469db99fd39bba1ca6d9a5653a70e2f12.pdf
    note: 44 页全文，文中五张原报告统计图表取自该 PDF
  - label: "Massenkoff and McCrory (2026). Labor Market Impacts of AI: A New Measure and Early Evidence."
    url: https://www.anthropic.com/research/labor-market-impacts
    note: Anthropic，AI 就业影响前序研究
  - label: "Eloundou et al. (2024). GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models."
    url: https://arxiv.org/abs/2303.10130
    note: Science 2024 / arXiv，LLM 任务暴露度基线
  - label: "Acemoglu and Restrepo (2019). Automation and New Tasks: How Technology Displaces and Reinstates Labor."
    url: https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3
    note: Journal of Economic Perspectives，自动化与生产率阈值
  - label: "Autor (2015). Why Are There Still So Many Jobs? The History and Future of Workplace Automation."
    url: https://www.aeaweb.org/articles?id=10.1257/jep.29.3.3
    note: Journal of Economic Perspectives，环境控制与波兰尼悖论
  - label: "Jones and Tonetti (2026). Past Automation and Future A.I.: How Weak Links Tame the Growth Explosion."
    url: https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf
    note: Stanford Working Paper，弱链条约束与增长上限
  - label: "Rivière and Denain (2026). Where Autonomy Works: Evaluating Robot Capabilities in 2026."
    url: https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026
    note: Epoch AI，机器人能力与清洁作业速度评估
  - label: "Brooks (2025). Why Today's Humanoids Won't Learn Dexterity."
    url: https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/
    note: 关于灵巧手与触觉感知的技术评论
  - label: "National Center for O*NET Development (2025). O*NET Database."
    url: https://www.onetcenter.org/database.html
    note: 职业与任务描述数据源
---

Anthropic 在 2026 年 9 月 30 日发布了一份 44 页的研究报告[《What work can robots do?》](https://www.anthropic.com/research/what-work-can-robots-do)（[全文 PDF](https://assets.claude.com/401a473469db99fd39bba1ca6d9a5653a70e2f12.pdf)），作者为 Russell Legate-Yang 与 Maxim Massenkoff。
报告没有去押注人形机器人或某一具身路线五年后是否突破，而是直接以当下已经证实的机器人能力为基准，逐条评估美国近九百个职业的工作任务，并估算了真实部署的全周期成本。
核心结论呈现出一组悬殊的对比：按技术能力计算，今天的机器人已经能在某种条件下完成美国 74% 的物理任务，占全美总工时的 34%，与大语言模型（Large Language Model，LLM）叠加后覆盖了 81% 的工作时间；但将硬件采购、场地改造、系统集成、维护和人工监护全部计入年化成本后，当前真正比人类工人便宜的任务仅占全部工时的 0.3%。
如果机器人价格沿用 1990 年代以来每年下降约 3% 的历史趋势，要让具备成本竞争力的任务比例提升到 10%，需要约 40 年。
在能力瓶颈内部，手部灵巧操作单独限制了 50% 的物理任务，而大模型最擅长改进的规划与推理仅限制了 8%。

> "We find that robots can already perform 74% of physical tasks in the US, making up 34% of working hours. Robots and LLMs together expose all but one-fifth of employment." (p. 2)

> "But we also find significant barriers to adoption: most robots require highly structured environments, and are cost-competitive with people for just 0.3% of work. If robot price declines follow past trends, it will take 40 years for that share to reach just 10%." (p. 3)

本文依次拆解这份报告的方法与记号、环境控制分级、职业与人群结构、LLM 叠加覆盖、落地阻碍以及全周期成本模型。
文中的公式是根据原报告正文与图表脚注中的文字定义写出的显式记号，所有统计数字均来自[原报告 PDF](https://assets.claude.com/401a473469db99fd39bba1ca6d9a5653a70e2f12.pdf)。

## 问题设定与评估框架

过去关于 AI 劳动力市场影响的研究主要围绕数字工作展开（[Eloundou et al., 2024](https://arxiv.org/abs/2303.10130)；[Massenkoff and McCrory, 2026](https://www.anthropic.com/research/labor-market-impacts)）。
但在美国总工时中，物理任务占比接近一半，宏观生产率提升离不开实体自动化。
预测未来哪种硬件形态或感知路线胜出具有高度不确定性（如纯视觉与视触觉路线之争，见 [Brooks, 2025](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/)），作者因此以当下的可观测能力为基准，评估机器人今天能做哪些岗位的工作。

> "Current capabilities are also concrete and measurable, while forecasts of future capabilities must bet on which technologies will succeed." (p. 3)

作者用 50 年历史数据检验了这一前提：按 1977 年以来各时期的机器人能力为历史职业重新打分，在控制行业趋势等混杂变量后，历史上暴露度越高的职业在随后数十年工资与就业降幅越大。
现实部署亦呈现同样路径：人形机器人目前仍优先在汽车工厂与物流仓库等结构化场所测试，Counterpoint Research 2026 年的统计显示多数人形出货仍用于表演与数据采集。

![Anthropic 机器人能力与环境分级、落地阻碍及典型职业年化成本对比综合统计图](./fig-exposure-cost.png "Anthropic 报告的能力分布、落地阻碍与典型职业成本综合统计图。")

### 物理任务筛选与机器人的边界

报告以美国劳工部的 [O*NET](https://www.onetcenter.org/database.html) 数据库为基础，覆盖约 900 个职业和 19,000 条任务描述，并结合 2025 年美国劳工统计局（Bureau of Labor Statistics，BLS）的就业数据进行加权。
作者先用 Claude 按物理、认知与人际三个维度为任务打分，筛出 7,594 条不依靠机器人便无法自动化的物理任务。
例如“Dig trenches（挖沟）”属于物理任务，“Teach dance students（教舞蹈）”同样计入物理任务（同时包含认知与人际要求），而打字员使用计算器核对账目虽然涉及手部动作，但不需要实体机器人即可数字化，因此不计入。

报告对机器人的界定非常克制，限定为“能够感知环境并自主行动的物理机器”。
据此，能够扫描车身并自动调节喷头的洗车机属于机器人，而完全由外科医生实时遥操作的达芬奇手术系统则被排除在外。

> "We take robots to mean autonomous physical machines that sense and act, which includes car washes that scan cars to adjust sprayers and excludes teleoperated surgical machines fully controlled by a surgeon." (p. 4)

### 环境控制分级与暴露度指数

机器人与人类在物理世界中的核心差距在于环境适应能力（[Autor, 2015](https://www.aeaweb.org/articles?id=10.1257/jep.29.3.3)）。
作者据此提出了一套按环境控制程度递增的 4 级任务评分标尺 $e_i \in \{0, 1, 2, 3\}$，其定义与物理任务工时占比如下。

| 等级 | 环境要求 | 判定标志（原报告 Figure 2）| 占物理任务工时 | 代表任务与引用系统 |
| --- | --- | --- | --- | --- |
| E0 | 任何环境均无法完成 | 即使专门搭建机器环境亦无可用系统 | 26.3% | 用刷子染发；木工搭设高空脚手架 |
| E1 | 专用机器人环境 | 场地围绕机器而非围绕人建设 | 49.8% | 医院配餐流水线（Chef Robotics）；车轮定位（Fori Automation）|
| E2 | 结构化人类工作场所 | 由机构维持布局与进出秩序 | 22.0% | 超市货架巡检（Simbe）；医院送药（Relay Robotics）|
| E3 | 非结构化开放环境 | 无机构控制现场，布局与物体随机变化 | 1.9% | 城市道路客运（Waymo）；农田耕作（John Deere）|

> "Mark of E1: the setting is built around the machine, not around people." (Figure 2, p. 7)
> "Mark of E2: an institution controls the premises and keeps them to a working standard." (Figure 2, p. 7)
> "Mark of E3: no institution controls the setting or keeps it to a working standard." (Figure 2, p. 7)

由于 O*NET 的任务陈述高度简略，容易忽略对人类轻而易举、对机器人却极难完成的隐性细节（莫拉维克悖论与波兰尼悖论），评估拆分为三步。

1. 场景展开：让 Claude 为每条任务生成现实工作中的具体执行示例及发生频率。
2. 证据检索：让 Claude 联网检索真实部署、商业销售或公开演示并直接引用原文，结合可靠性、错误率与速度与人类对齐（去掉仅靠演示的样本后总体结果相近）。
3. 多数决定级：取机器人能完成至少一半加权工时的最宽松环境等级作为 $e_i$。

以“挖沟”为例，约 25% 的时间是在空地开挖直线沟渠，Built Robotics 自主挖掘机可以胜任（E3），但另有 20% 的时间需在既有地下管线与电缆旁小心手工挖掘（E0），因精细手工场景占多数，整条任务最终判为 E0。
自动驾驶出租车在 2010 年代初仅能在 Mcity 等模拟小镇行驶，评为 E1，如今在真实城市道路运营则升至 E3。

将职业 $j$ 的任务集合记为 $\mathcal{T}_j$，用 Claude 估算该职业花在任务 $i$ 上的时间占比 $w_{j,i}$（满足 $\sum_{i \in \mathcal{T}_j} w_{j,i} = 1$），非物理任务令 $e_i = 0$，则职业 $j$ 的机器人暴露度指数（0 至 3 分）定义为加权平均：

$$
E_j = \sum_{i \in \mathcal{T}_j} w_{j,i}\, e_i, \qquad e_i \in \{0, 1, 2, 3\}.
$$

## 能力分布与高暴露人群

将所有任务按职业内工时占比与 BLS 就业人数加权后，美国全经济的工作时间结构清晰地分为两块：认知与人际任务占 54%，物理任务占 46%。
在 46% 的物理工时中，12% 属于当前完全无法自动化的 E0，23% 属于 E1，10% 属于 E2，真正能在 E3 开放环境中执行的任务仅占全美总工时的 1%。

![按机器人环境控制等级划分的美国全经济工时分布](./still-exposure-bars.png "按机器人环境控制等级划分的美国全经济工时分布，图表来自原报告。")

这一拆分降低了“74% 物理任务可由机器人完成”给人的直观冲击。
在机器人能够覆盖的 34% 全美工时中，约三分之二（23% / 34%）停留在 E1，前提是必须围绕机器重构产线、夹具和隔离设施；能够直接进入人类已有工作场所（E2）的占 10%，而适应非结构化世界（E3）的仍只有 1%。

按暴露度指数 $E_j$ 对就业人数不少于 2 万的职业排序，前十名中有九个是车辆或工程农机操作岗位。

![美国机器人暴露度最高的前十类职业及对应代表系统](./still-top-occupations.png "美国机器人暴露度最高的前十类职业及对应代表系统，图表来自原报告。")

> "Of these 10 occupations, 9 are vehicle operators. Robots cited for driving jobs include autonomous cars, tractors, trucks, and pavers." (p. 9)

出租车司机以 2.2 分居首（核心驾驶任务达 E3，引用 Waymo；BLS 的 4.1 万人仅计入雇员，不含网约车独立承包商）。
其后依次涵盖农机（John Deere）、轻型卡车（Gatik）、叉车（Fox Robotics）与摊铺压路机（引用了徐工 XCMG 无人车队）等车辆岗位。
前十中唯一非驾驶职业是回收与再生分拣工（1.7 分，147.5 万人，AMP Robotics 视觉吸盘分拣线）。

即使两个职业综合得分接近，内部自动化瓶颈也可能完全不同。
干墙批灰工（1.6 分）呈两极分化：抹泥浆压纸带这类柔软脏活机器人完全无法胜任（26% 工时，E0），但后续墙面扫描、喷涂与打磨已可由 Canvas 机器人在工地自主完成（41% 工时，E3）；回收分拣工（1.7 分）则覆盖广泛，超四分之三工时落在 E2，仅 8% 为 E0。
前者易被前置脏活卡成瓶颈，后者更可能由大型分拣中心先行导入。

> "Robots are highly capable at specific tasks for tapers, while for recycling workers exposure is broader, but robots are less adaptable. Messy tasks for tapers may bottleneck automation." (p. 11)

利用 2020 至 2024 年美国社区调查（American Community Survey，ACS）与 BLS 职业需求调查，对比机器人暴露度最高前 20% 工人（平均指数 1.3）与零暴露工人（0.0），可以看到与 LLM 几乎镜像相反的人口结构：高暴露群体中女性低 20.0 个百分点（31.2% 对 51.2%），本科及以上学历低 54.9 个百分点（8.3% 对 63.2%），平均时薪低 30.09 美元（22.88 美元对 52.97 美元），失业率高出一倍以上（5.2% 对 2.2%）。
在劳动强度上，高暴露群体 79.1% 的工时处于站立状态，85.5% 需弯腰蹲跪作业，60.7% 经常搬运重物，54.6% 在户外作业，暴露于极端高温与有害污染物的比例分别是零暴露群体的 21 倍与 11 倍。

> "This exposure pattern is in many ways the opposite of what’s typically found for LLMs." (p. 12)

## LLM 叠加覆盖与落地阻碍

为了观察实体机器人是否在 LLM 之外拓展了就业冲击面，作者引入了 [Eloundou et al. (2024)](https://arxiv.org/abs/2303.10130) 的任务级 LLM 暴露指标 $\beta_i$（衡量 LLM 能否将任务耗时缩短至少一半），并在每条任务上取 LLM 暴露度与机器人 E1 及以上暴露指示函数的最大值，构建联合暴露度：

$$
E_j^{\text{all}} = \sum_{i \in \mathcal{T}_j} w_{j,i} \max\bigl(\beta_i,\ \mathbb{1}[e_i \ge 1]\bigr).
$$

按美国标准职业分类的 22 个大类绘制雷达图后，两类技术的互补性非常直观。

![各职业大类在纯 LLM 与叠加机器人后的暴露度对比雷达图](./still-llm-robot-radar.png "各职业大类在纯 LLM 与叠加机器人后的暴露度对比雷达图，图表来自原报告。")

> "Overall, around half of work is exposed to LLMs alone, but that rises to 81% when considering robots." (p. 14)

仅考虑 LLM 时，全美约一半工作任务处于暴露区间，集中在管理、金融、计算机、法律与办公行政等脑力岗位；叠加机器人后，运输与物料搬运的暴露度从不足 15% 跃升至约 90%，生产制造、农林渔业、餐饮备餐与清洁维护大幅补齐，办公与行政支持由于兼具电脑作业与轻体力任务而接近 100%。
总体工时暴露率由此上升至 81%，且所有 22 个职业大类的合并暴露度均不低于 40%。

余下约 19% 既未暴露于 LLM 也未暴露于机器人的工作，主要集中在个人护理与服务（约 40% 暴露）、医疗支持、社区社会服务以及安装维修。
对这些未暴露任务聚类后可以发现，它们通常同时具备面对面高频人际互动、直接接触人体的精细操作以及严格法规约束，例如医疗场景中的“给药并监测患者不良反应”。

针对所有物理任务（无论是否处于 E1 至 E3），作者在附录 C.2 中进一步让 Claude 评估阻碍规模化落地的四类因素：成本、能力、人类偏好与法规，并将能力短板细分为灵巧操作、规划与推理、移动与力量以及感知四个维度。

> "Capabilities prevent adoption for around 70% of physical tasks. Manipulation capabilities stand out: half of physical tasks wouldn’t be automated at scale unless robots become more adept at touching and handling objects. Shortcomings in planning and reasoning skills, which AI seems most likely to improve, limit robot automation for 8% of physical tasks." (p. 15)

这组拆分对具身智能研发路线具有直接的参考意义。
除几乎所有任务都绕不开的成本外，能力短板阻碍了约 70% 的物理任务，其中仅手部灵巧操作（例如理顺缠绕的电线）就单独卡住了 50% 的物理任务；相比之下，大模型和视觉-语言-动作模型（Vision-Language-Action，VLA）最容易带来增益的规划与推理能力，仅构成 8% 物理任务的瓶颈。
报告特别提醒，如果机器人“变聪明了”但手部操作仍落后于人类，能力进步的不均衡依然会拖慢实际落地。

> "Uneven progress in capabilities could also slow adoption, if robots became smarter but still couldn’t handle objects like humans." (p. 16)

在非技术因素方面，人类偏好阻碍了约 25% 的物理任务，原因既包括安全信任（例如替婴幼儿穿衣换尿布），也包括消费者本身为社交体验付费（例如餐厅迎宾与餐酒介绍）。
现行法规阻碍了 14% 的物理任务，主要集中在医疗、安保与教育；而在备餐、清洁、制造、建筑、维修和物料搬运这些占物理工作一半的领域，法规阻力反而较小。
偏好与法规合并影响约 30% 的物理任务，即便机器人未来足够强大且廉价，这部分任务仍可能作为弱链条拖累整体生产率增速（[Jones and Tonetti, 2026](https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf)）。

## 全周期成本与长期推演

与软件和 LLM 边际复制成本接近零不同，实体机器人受限于昂贵的硬件、现场集成与运维成本，因此区分“能力覆盖”与“具备成本竞争力”至关重要。

> "Robots made with pricey hardware aren’t as easily copied and distributed as software or LLMs." (p. 16)

为了在统一口径下对比机器人与人工，作者采用全周期年化成本框架：先让 Claude 估算一名工人一年在该任务上的标准产出（如面包师整形面团约 18 万个/年），再基于前文引用的商用系统估算同等产出的全部部署费用（含采购、配件、场地改造、系统集成、运维、软件、能耗、兼职人工监护、保险与报废处理），固定投入按设备寿命与资金成本年化，并跨小店、中型厂与工业厂取平均。
汇总到职业层面时，剔除多任务共用设备的重复计数并补入多机协作开销，记该职业暴露任务的机器人年化总成本为 $C_j^{\text{rob}}$。
将其与职业中位总用工成本 $L_j$（BLS 工资加带薪休假、保险、退休金及雇主税）乘以暴露任务工时占比 $s_j$ 对比，若机器人价格统一下降比例 $d \in [0, 1)$ 后低于人工，则盈亏平衡降本阈值 $d_j^\star$ 为：

$$
(1 - d)\, C_j^{\text{rob}} < s_j L_j \quad \Longleftrightarrow \quad d > d_j^\star = 1 - \frac{s_j L_j}{C_j^{\text{rob}}}.
$$

报告在 Figure 7 中列出了五个典型物理职业的详细成本账本。

![五类典型物理职业的人工薪酬与机器人年化部署成本对比](./still-robot-costs.png "五类典型物理职业的人工薪酬与机器人年化部署成本对比，图表来自原报告。")

五个岗位中，唯一在当前价格下具备成本竞争力的是手工打包与装箱工（全美 56 万人）。
该岗位 97% 的工时暴露于机器人，人工中位总薪酬为每年 4.9 万美元。
替代方案需要组合装箱机、搬运机器人（如 Boston Dynamics Stretch 或 Agility Robotics Digit）、视觉质检、自动开箱、贴标与封箱设备，前期投入超过 200 万美元，但可替代约 14 名工人；按 10 年使用寿命和 8% 资金成本年化并计入运维及人工监管后，折合每人每年 45,400 美元（固定 22,200 美元，可变 23,200 美元），比雇佣人类便宜约 2,500 美元。
这一测算与现实就业走向一致：美国手工打包工人数自 2015 年以来已减少 22%，BLS 预测到 2035 年该岗位将成为减员第 11 多的职业。

其余四个典型职业目前均明显贵于人工。
出租车司机最接近盈亏平衡：Waymo 级别车辆按单车 13.5 万美元估算，年化成本 57,800 美元，对照 89% 暴露工时对应的人工成本每年仅高出约 7,000 美元，当前主要受限于监管许可。
往后差距迅速拉大：洗碗工（47.7 万人）100% 任务可由机器人完成，但年化成本达 17.2 万美元，接近 4.5 万美元人工的 4 倍；焊工（41.6 万人）除自主焊接外还需搬运大件、攀梯焊接死角、质检与打磨，全套机器人年化 33.46 万美元，约合人工的 5 倍；保洁员（221 万人）现场难以标准化，机器人年化达 28 万美元，按暴露工时折算贵出约 8 倍，且 [Rivière and Denain (2026)](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026) 指出清洁机器人速度比人类慢最多 10 倍。

将全美所有职业按各自的价格分布代入上述不等式，便可绘出不同统一降本幅度 $d$ 下具备成本竞争力的全美工时占比曲线。

![不同假设降本幅度下机器人具备成本竞争力的全美工时占比曲线](./still-cost-decline-curve.png "不同假设降本幅度下机器人具备成本竞争力的全美工时占比曲线，图表来自原报告。")

> "Though robots can theoretically do tasks that add up to 34% of all work time, they are cost-competitive for just 0.3% today." (p. 19)

在当前价格（$d = 0$）下，具备成本竞争力的任务仅占全美总工时的 0.3%（涉及约 30 万名工人，其中机器人覆盖 95% 以上任务的岗位主要为打包工与轮胎制造工）。
若机器人成本统一下降 20%，具备经济可行性的物理工作覆盖约 280 万人的部分工时，合全美总工时的 0.8%；邮政投递员（94% 暴露，中位总薪酬 8.2 万美元，机器人年化 16.6 万美元）需要成本下降 54% 才能打平，而洗碗工、焊工与保洁员均需要 70% 至 80% 以上的降幅。
要使具备成本竞争力的任务达到全美总工时的 10%，需要机器人成本整体下降约 70%。

记工业机器人的历史年均降价率为 $r$，达到目标降幅 $d$ 所需年数 $T$ 满足复利关系：

$$
(1 - r)^T = 1 - d \quad \Longrightarrow \quad T = \frac{\ln(1 - d)}{\ln(1 - r)}.
$$

依据报告引用的政府与行业价格指数，自 1990 年代以来机器人价格年均下降约 $r \approx 3\%$。
代入该式可得，降本 20% 需约 $T \approx 7.3$ 年（报告记为约 7 年），降本 70% 需约 $T \approx 39.5$ 年（报告记为约 40 年）。

作者进一步把能力拓展纳入长期情景推演。
通过用当代机器人重评 1977 年的职业任务，报告发现无法完成的物理任务占比从 1977 年的 62% 降至如今的 24%，折合过去近 50 年机器人每年新攻克约 2% 原先无法完成的物理任务。
两种情景的时间线对比如下。

| 情景假设 | 年降本速度 | 年能力拓展速度 | 覆盖 50% 物理工时打平年份 | 覆盖 90% 物理工时所需时间 |
| --- | --- | --- | --- | --- |
| 历史基准情景 | 约 3% / 年 | 约 2% / 年 | 2085 年 | 超越世纪末 |
| 激进加速情景 | 质量调整降本快 4 倍 | 能力拓展快 2 倍 | 2050 年 | 约 53 年 |

报告同时给出两条重要的经济学补充。
其一，正如 [Acemoglu and Restrepo (2019)](https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3) 与 [Jones and Tonetti (2026)](https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf) 所强调的，机器与人工成本刚刚打平并不会触发生产率跃升，只有当机器远低于人工成本时自动化才会释放显著增长，且机器部署本身仍含人工监护与维修开销。
其二，模型假设所有任务匀速降本提能，但现实中研发资源高度非均匀：正如 [Eloundou et al. (2024)](https://arxiv.org/abs/2303.10130) 评估程序员与创意作家的 LLM 暴露度相近，但 AI 厂商将主要工程精力集中在了编码智能体上，机器人厂商虽常以家务作为演示，商业投入也可能优先流向反哺自身工厂制造的环节。

> "Humanoid demonstrations sometimes showcase household chores, for example, while robot makers may prioritize factory work useful to their own operations, much as AI companies prioritized coding agents." (p. 21)

## 方法局限与对具身智能的启示

阅读这份报告时，有四处边界与现实变量值得标出。

首先是渐进外推与技术跳级之间的张力。
这套基于当前能力的暴露度标尺经过了 50 年历史回测的检验，但若 AI 驱动的机器人通过强化学习与多模态策略在攀爬梯子或灵巧操作上取得非线性突破，原有从 E1 到 E3 的顺序可能被直接跨越。

> "Our exposure scale is predicated on the idea that jobs are more at risk when today’s robots already do them in some settings. We find that this way of assessing robots predicts historical labor market impacts. But AI-powered robots could leapfrog our scale and do work they cannot today, for example by learning to climb ladders or use their arms and grippers more deftly." (p. 21)

其次是成本曲线与劳动力价格的参照系。
分子端沿用了 1990 年代以来传统工业机械臂与日本央行机器人价格指数的 3% 年降幅，自动驾驶单车成本亦按 Waymo 13.5 万美元计价；在中国供应链深度介入激光雷达、关节模组与整机物料清单（Bill of Materials，BOM）后，新一代具身硬件的价格斜率未必延续过去三十年的工业机械臂规律（报告在摊铺机案例中引用了徐工，脚注亦提及宇树科技，但推演未调整供应链斜率）。
分母端看，美国打包工 4.9 万美元、保洁员 4.77 万美元的年总薪酬处于全球高位，在人工更便宜的经济体中，盈亏平衡线还会进一步后移。

第三是“专用产线账本”与“通用人形账本”的差异。
打包工之所以划算，是因为超 200 万美元的专用产线可同时替代 14 名工人；焊工与洗碗工贵出四至五倍，则源于当前只能拼装多台专用机器去覆盖一名多面手的工序。
这从经济学上解释了通用人形机器人持续吸引投入的逻辑：只有一台足够便宜的通用本体能够兼顾多项杂活，才可能改写多任务岗位的年化账本。
但前提仍回到报告的量化约束，手部灵巧操作卡住了 50% 的物理任务，若决策大脑率先成熟而末端操作滞后，通用本体的经济账依然难以打平。

最后是评估管线自身的误差。
任务分类、工时估算、案例检索与成本核算均由 Claude 执行；尽管 50 年回测验证了外部效度，且计入成本前后职业排序的秩相关系数达 0.95，具体到单个岗位的年化美元数额仍属近似量级，更适合用来判断结构分布与相对顺序，不宜当作精确财务模型直接套用。

综合来看，这份报告提供了一份清晰的实证坐标系：短期实体自动化最先兑现的，仍是驾驶类岗位与具备规模化产线条件的仓储打包；而决定具身智能能否跨出 0.3% 成本门槛的，最终仍是手部灵巧操作、非结构化环境泛化与打破历史斜率的硬件降本速度。
