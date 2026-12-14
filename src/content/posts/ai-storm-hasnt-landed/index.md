---
title: "AI 泡沫论纯属刻舟求剑，席卷全行业的风暴还没登陆罢了"
description: "从周日花不到一天、少于 10 个 prompt 手搓 3A 游戏 demo 的一线体感出发，结合 US Census BTOS、Anthropic、Stanford ADP、METR、生产率 J 曲线、Perez 资本周期、Jevons 悖论与 Baumol 成本病，拆解能力悬置、SaaS 重估、就业断层与后 AI 时代的社交溢价和 ADHD 红利。"
date: 2026-12-14
series: notes
tags: [AI, Capability Overhang, 生产率悖论, 宏观与股市, 超级个体, ADHD]
cover: ./cover.jpg
coverAlt: AI 泡沫论纯属刻舟求剑，席卷全行业的风暴还没登陆罢了，左侧展示能力悬置实证与生产率 J 曲线，右侧总结市场重定价与个体洗牌五条判断
platforms: []
links:
  - label: "David, P. A. (1990). The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox."
    url: https://www.jstor.org/stable/2006600
    note: American Economic Review, 80(2), 355-361
  - label: "Brynjolfsson, E., Rock, D., and Syverson, C. (2021). The Productivity J-Curve: How Intangibles Complement General Purpose Technologies."
    url: https://www.aeaweb.org/articles?id=10.1257/mac.20180386
    note: "American Economic Journal: Macroeconomics, 13(1), 333-372"
  - label: "Perez, C. (2002). Technological Revolutions and Financial Capital: The Dynamics of Bubbles and Golden Ages."
    url: https://carlotaperez.org/publications/
    note: Edward Elgar Publishing，安装期与展开期技术金融周期
  - label: "Baumol, W. J. (1967). Macroeconomics of Unbalanced Growth: The Anatomy of Urban Crisis."
    url: https://www.jstor.org/stable/1812111
    note: American Economic Review, 57(3), 415-426，鲍莫尔成本病
  - label: "Acemoglu, D., and Restrepo, P. (2019). Automation and New Tasks: How Technology Displaces and Reinstates Labor."
    url: https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3
    note: Journal of Economic Perspectives, 33(2), 3-30
  - label: "Jones, C. I., and Tonetti, C. (2026). Past Automation and Future A.I.: How Weak Links Tame the Growth Explosion."
    url: https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf
    note: Stanford Working Paper，弱链条瓶颈与增长约束
  - label: "Brynjolfsson, E., Chandar, B., and Chen, R. (2025). Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence."
    url: https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/
    note: Stanford Digital Economy Lab，ADP 薪资数据实证
  - label: "U.S. Census Bureau (2025-2026). Business Trends and Outlook Survey (BTOS)."
    url: https://www.census.gov/data/experimental-data-products/business-trends-and-outlook-survey.html
    note: 美国人口普查局高频企业 AI 采用追踪
  - label: "Massenkoff, M., and McCrory, P. (2026). Labor Market Impacts of AI: A New Measure and Early Evidence."
    url: https://www.anthropic.com/research/labor-market-impacts
    note: Anthropic Research，理论能力与现实覆盖对比
  - label: "Handa, K., et al. (2025). Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations."
    url: https://arxiv.org/abs/2503.04761
    note: arXiv，Anthropic Economic Index
  - label: "Legate-Yang, R., and Massenkoff, M. (2026). What work can robots do?"
    url: https://www.anthropic.com/research/what-work-can-robots-do
    note: Anthropic Research，物理世界自动化暴露度与全周期成本
  - label: "Kwa, T., et al. (2025). Measuring AI Ability to Complete Long Software Tasks."
    url: https://arxiv.org/abs/2503.14499
    note: arXiv，METR 长程任务时间视距
  - label: "Stanford HAI (2026). AI Index Report."
    url: https://hai.stanford.edu/ai-index/2026-ai-index-report
    note: Stanford HAI，推理成本降幅与企业采用年度基准
  - label: "YusenTheBot (2026). 不到一天、少于 10 个 prompt 手搓 3A 级别游戏 demo."
    url: https://x.com/YusenTheBot/status/2132314095286452269
    note: 作者 X 原帖实测
---

> **TL;DR**
> 我周日花不到一天、少于 10 个 prompt 零额外预算手搓出 3A 游戏 demo 后，再看外面吵“AI 没创造更大价值、全是泡沫”只觉得荒唐。
> 全美企业 AI 采用率才 17%-20%，最卷的计算机岗位现实覆盖率只有 33%，物理工时里比人便宜的更是只有 0.3%，我们还在生产率 J 曲线谷底和 Perez 周期的安装期，大风暴压根没到岸。
> 等防波堤一垮，冲击波会先从底部锯断 22-25 岁初级白领的学徒阶梯，按人头收费的传统 SaaS 会被席位收缩、企业自研和推理成本两头夹击，股市也会在 90 天财报和数年组织重构的错配里剧烈洗牌，长期定价权最终流向算力电力这类物理底座、超级分发入口以及受 Baumol 成本病保护的线下体验与信任资产。
> 落到个体身上，技术和纯屏幕审美都会通缩，信息差推平后剩下的硬 gap 是人与人的社交，真正抗替代的只有真实人类体验；未来属于花半天学皮毛就能让 AI 拉满 90% 交付的超级多面手，史诗级利好天生多线程的 ADHD，而守住精神健康和身体健康，才是扛过这场洗牌的底线。

上个周日，我给自己定了个有点离谱的周末实验：不招美术，不买现成资产，不搭传统研发管线，就靠一个 AI 月度订阅、前后少于 10 个 prompt，花了一天不到的时间，硬是在 Blender 里搓出了一个 [3A 级别的游戏 demo](https://x.com/YusenTheBot/status/2132314095286452269)，除了订阅费一分钱没多花。
合上电脑去倒水的时候，我盯着杯子发了会儿呆，后背有点发凉。
两年前要做这么个东西，得先写 BP、拉融资、招程序美术和关卡策划，磨合大半年还不一定跑得出这个成色。
现在就是一个普通周日，一壶咖啡没喝完，它就在屏幕上自己动起来了。

可只要走出终端、打开社交网络，外面吵的完全是另一个平行宇宙。
每天都有人说大模型除了写周报、吐 AI slop、糊弄作业，既没让普通人生活变好也没拉动 GDP，企业烧了那么多预算财报里连个响都听不见，妥妥的郁金香泡沫。

前两天刷到冯骥随口写的一句判断，正好戳中这种割裂感：前沿 AI 在各行各业的覆盖率还非常之低，真正的大冲击还远远没有开始，真正的大风暴还根本没有到岸。
顺着这句话，我把最近读过的几篇经济学和劳动力市场实证论文重新拼了一遍，越拼越觉得脊背发冷，今天这点焦虑连风暴外围云系都算不上。

## 一边是终端里的降维，一边是 17% 的真实渗透率

把当下“AI 没创造更大价值”的唱衰论放到实测数据里，破绽大得离谱。
它错把“渗透还没开始”当成了“技术没用”。

先看最基础的企业覆盖率。
美国人口普查局的 [BTOS (Business Trends and Outlook Survey)](https://www.census.gov/data/experimental-data-products/business-trends-and-outlook-survey.html) 从 2025 年底到 2026 年中持续追踪全美企业，真正在业务环节里用上 AI 的公司比例一直趴在 17% 到 20%，按雇员规模加权也才 32%，4 人以下小微企业不到两成。
连最表层的“装上试试”都没过半，拿这个渗透率去审判通用技术能不能改写 GDP，就跟刚通了村口网线就宣布电商是伪需求一样荒唐。

再看能力天花板和现实职场之间的鸿沟。
Anthropic 研究员 Maxim Massenkoff 和 Peter McCrory 在 2026 年 3 月发表的 [Labor Market Impacts of AI](https://www.anthropic.com/research/labor-market-impacts) 里，拿理论能力对照真实办公里的 observed exposure。
哪怕在 AI 最卷的计算机和数学领域，大模型理论上能覆盖 94% 的任务，现实职场里观察到的覆盖率才 33%；办公与行政支持岗位的理论上限同样高达 90%，现实部署依然远远滞后。
他们更早的 [Anthropic Economic Index](https://arxiv.org/abs/2503.04761) 也测出，全社会只有约 4% 的职业在超过四分之三的日常工作里用到了 AI。

大公司的表里不一更明显。
[Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report) 和 McKinsey 调研里，88% 的企业宣称至少在一个环节用上了 AI，可核心业务里真正跑起来的 autonomous agents 比例还趴在个位数；MIT Project NANDA 的 *The GenAI Divide* 报告更是统计出，95% 的企业 GenAI 试点还没打出可衡量的财务回报。
物理世界的摩擦力还要再乘以十倍，Anthropic 在 2026 年 9 月的 [What work can robots do?](https://www.anthropic.com/research/what-work-can-robots-do) 里算过全美近九百个职业的全周期成本：机器人叠加大模型技术上能覆盖 81% 的工时，可把硬件、改造、集成和运维全算进去，当下比人便宜的只占 0.3%。

![前沿 AI 理论能力与现实覆盖的四组实证对比](./fig-capability-overhang.png "前沿 AI 在代码、企业流程、物理工时与全美企业覆盖中的理论上限与现实落地差距。")

## 生产率 J 曲线与 Perez 周期：为什么暴风雨前最平静

很多做金融和做产品的人一看历史论文就犯困，但 Paul A. David 1990 年在 *American Economic Review* 上写的那篇 [The Dynamo and the Computer](https://www.jstor.org/stable/2006600)，讲的事荒诞得像今天大公司的翻版。

1987 年诺奖得主 Robert Solow 吐槽过“到处都能看到计算机时代，唯独在生产率统计里看不到”，即著名的 Solow Paradox。
Paul David 顺着这个谜题扒了电气化的老底：1880 年代商用发电站就已供电，美国制造业生产率爆发却等到 1920 年代，整整滞后 40 年。
那几十年工厂主干的事极其荒谬：拆掉大蒸汽机，原位塞进一台巨型电动机，多层厂房和头顶的皮带传动轴一根没拆，效率当然纹丝不动。
直到老厂房折旧淘汰，新工厂按 unit drive 给每台机床配独立小电机、改成单层流水线，旧制造业才被连根拔起。

Erik Brynjolfsson、Daniel Rock 和 Chad Syverson 在 2021 年的 [The Productivity J-Curve](https://www.aeaweb.org/articles?id=10.1257/mac.20180386) 把这套机理画成了一条 J 型曲线。
通用技术落地前期，企业得先把预算和人手砸进看不见的无形资产：重写 workflow、拆部门墙、清数据、改审批和风控。
这些在财报上全算当期费用，新产出还在路上，所以账面生产率会先往下蹲一截。
今天 95% 的试点没 ROI，就是因为大公司往旧审批流上糊个聊天框就叫转型，跟 1895 年拿电动机顶替蒸汽机没有任何区别。

可这回最恐怖的是，模型那一头压根没在等企业慢慢折旧。
Stanford AI Index 显示，GPT-3.5 同等水准的推理成本在两年内从每百万 token 20 美元砸到 0.07 美元，暴跌 280 倍。
评测机构 METR 在 [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) 里测出，前沿 AI 以 50% 成功率自主完成复杂任务的等效人类耗时上限，历史上每 7 个月翻一倍，2024 年后还在加速。

把技术经济学家 Carlota Perez 在 [Technological Revolutions and Financial Capital](https://carlotaperez.org/publications/) 里总结的周期叠上去，坐标就清清楚楚了：每轮技术革命都先走金融资本主导的“安装期”（砸基建、讲故事、吹估值），撞上一轮惨烈的“拐点洗牌”清空套壳玩家后，才进入生产资本主导、现金流爆发的“展开期”。

![生产率 J 曲线与 Perez 技术金融周期叠加示意图](./fig-productivity-jcurve.png "通用技术的能力增长曲线、生产率 J 曲线与资本周期阶段对照（示意）。")

两条曲线中间越撑越大的空白叫 capability overhang。
就算全世界的实验室今晚拔掉所有训练集群电源，现有模型堆出来的能力悬置也够消化好几年。
而且别拿电气化那 40 年安慰自己：电灯时代要等红砖厂房熬过几十年折旧，软件和知识工作没有混凝土墙可拆。
只要细分行业里跑出两三家 AI-native 新公司，用十分之一成本把老玩家报价按在地上摩擦，防波堤就会以远超电气化的速度溃坝，冲击波会把整片中层白领、传统外包链和旧软件商业模式从地基掀翻。

## 冲击波传导：就业、宏观经济与股票市场的重定价

写到这里，大家最关心的肯定是个现实问题：这道冲击波砸到未来社会、就业、宏观经济和股票账户上，到底长什么样？
我不装预言家，也没法报下个月涨跌，但顺着经受过上百年检验的经济学铁律往下推，几张牌已经摊在桌上了。

### 就业与社会：阶梯是从底部被悄悄锯断的

很多人以为 AI 冲击就业的画面是某天大公司突然裁掉一半人、失业率垂直飙升，没看见这一幕就觉得安全了。
真实世界的破坏方式阴险得多。

Erik Brynjolfsson、Bharat Chandar 和 Ruyu Chen 在 2025 年基于 ADP 真实薪资数据发布的 [Canaries in the Coal Mine?](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/) 抓到了煤矿里的第一批金丝雀：在软件开发、客服这类 AI 高暴露行业里，22 到 25 岁初级从业者的就业人数已经相对下滑了 13% 到 16%，而资深员工暂时还没动。
Anthropic 2026 年的劳动力市场报告同样独立交叉验证了 22 到 25 岁新人招聘放缓的信号。

想想这背后意味着什么。
老板们并没有大张旗鼓地开除老员工，他们只是发现，一个资深架构师配上一群后台 agents，干的活已经顶得上原来带五个应届生，于是默默关掉了校招和初级岗的口子。
短期看宏观失业率风平浪静，往后推五年却是个巨大的社会断层：初级学徒阶梯从底部被锯断了，下一代年轻人怎么完成从 0 到 1 的职业积累？
更深一层，Acemoglu 和 Restrepo 在 [Automation and New Tasks](https://www.aeaweb.org/articles?id=10.1257/jep.33.2.3) 里早点破过分配逻辑：只要自动化替代旧任务的速度持续快于创造新任务的速度，智能就会从“雇人发工资”变成“买算力与买 token”。
国民收入里的劳动报酬占比会被持续挤压，资本和算力所有者的占比会继续飙升，社会分化会比移动互联网时代剧烈得多。

### 宏观经济的两条暗线：Jevons 悖论与 Baumol 成本病

把宏观账本拆开，未来十年经济里会同时出现两个看起来完全相反、其实互为因果的现象。

第一条是 Jevons Paradox，1865 年研究蒸汽机烧煤时发现的铁律：单价越便宜，总消耗量反而暴涨。
推理成本两年跌 280 倍，算力账单缩水了吗？
恰恰相反，便宜到可以挥霍之后，人类从每天敲几条聊天 prompt 跳到让多智能体通宵跑任务、单月消耗几十万亿 token，对底层电力、电网、散热、存储和先进制程的吞噬只会更疯狂。

第二条是 Baumol's Cost Disease，出自 William Baumol 1967 年的 [Macroeconomics of Unbalanced Growth](https://www.jstor.org/stable/1812111)，再叠上 Charles Jones 和 Christopher Tonetti 在 2026 年的 [Past Automation and Future A.I.](https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf) 弱链条模型（Weak Links）。
结论极其反直觉：可数字化部门的生产率趋近无穷大、价格跌向零时，经济租金不会消失，而是全部涌向那些**没法被自动化加速的弱链条**。
代码、文案、图片、视频越接近免费，卡在物理现场、强合规审批和真人信任里的环节，在 GDP 里的占比和相对价格反而会越涨越贵。

### 股票与资本市场：三个肉眼可见的结构分化

把 J-Curve、Perez 周期、Jevons 和 Baumol 拼到股票市场里（这里只讲结构推演框架，不构成具体投资建议），未来几年的市场大概不会是齐涨齐跌的温水行情，而是惨烈的估值大迁徙。

首先承压最狠的，是按人头收费的传统 Seat-Based SaaS 和初级知识外包。
过去二十年华尔街最爱 SaaS，因为每多卖一个员工账号边际成本几乎为零，毛利率稳在 80% 到 90%。
现在这套印钞机两头挨刀：客户用 agent 缩减初级席位，账号数直接萎缩；McKinsey 调研里已经有 32% 的企业干脆用 AI 自研内部软件、不再采购商业套件；就算老 SaaS 咬牙接上 AI 功能，后台每次推理都要付真金白银的 token 账单，毛利率被硬生生从 85% 压向 50% 到 60%。
不能从“卖席位”成功切成“按结果付费（outcome-based）”或者没有独家系统数据锁死的软件股，估值中枢大概率要经历长期重估。

其次，资本市场一定会反复爆发“Perez 拐点恐慌”。
华尔街的财报周期是按 90 天算的，企业重塑 workflow 的 J 曲线却是按 3 到 7 年算的。
这个天然的时间错配注定了，在基础设施狂飙和企业利润真正兑现之间，市场必然会周期性地陷入“Capex 过剩、AI 变现不及预期”的剧烈回撤和杀估值，就像 2000 年光纤铺满北美之后先迎来一场惨烈崩盘，活下来的人再吃掉整个互联网黄金二十年。

最后，真正能长期收过路费的筹码，正沿着两条线高度集中。
一条是“喂养比特的原子”：在 Jevons 悖论下，算力芯片、先进封装、HBM 存储、电力供应、电网设备与液冷散热，握着硅基世界绕不开的硬物理天花板。
另一条是“比特免费后的稀缺瓶颈”：握着真实流量入口与闭环数据的超级分发平台、拥有强监管牌照和兜底责任的实体服务、以及受 Baumol 成本病保护的线下真实体验和稀缺实物资产。

![冲击波在就业、宏观与股票市场的传导重定价地图](./fig-macro-market-map.png "智能成本暴跌经由就业断层、资本周期与稀缺瓶颈传导至资产重定价的框架（示意）。")

## 落到个体身上：技术、审美、体验与社交的洗牌

看完宏观账本再落回个体，很多我平时跟同行聊透的暴论，背后其实全有严丝合缝的经济学支撑。

### 技术不重要，连纯屏幕里的审美都会被攻克

前两年工程圈还在给自己留体面，说 AI 只会写 boilerplate，复杂系统架构还得靠老法师。
等 agent 能独立扛下整仓重构和跑通测试，大家又迅速退守第二道心理防线：行吧，技术不重要了，以后拼的是审美，是 taste。

周日自己用不到 10 个 prompt 拉出 3A 游戏 demo 那一刻，我觉得连最后这块遮羞布也快兜不住了。
大家总喜欢把屏幕里的审美说成某种玄学灵气，可放到生成模型和搜索空间里看，视觉构图、光影层次、文案节奏和交互调性，在很大程度上都是高维模式对齐加上海量并行采样后的优胜劣汰。
模型吞过人类几千年的艺术史、建筑史和影视工业素材，还能在后台一秒抽卡一万次再用 verifier 挑最优解。
只要交付物最终停留在像素和文字里，纯屏幕的硬技术和纯屏幕的 taste 都在同步 commoditize，边际成本奔着零去。

### 真正抗替代的，全绑死在真实人类体验上

对照 Baumol 成本病和 Anthropic 那个 0.3% 的物理世界成本底线，就能明白为什么往后真正抗替代的，全是和真实人类体验强绑定的东西。

凡是能装进屏幕、能被 benchmark 打分、能被 verifiable reward 验收的交付，迟早卷成免费水电。
硅基算力打不穿的堡垒全在原子世界里：跟老友在夜宵摊喝酒吹牛的烟火气，线下演出现场的荷尔蒙，亲手做木工或跑完半马的肉身反馈，还有关键项目拍板时，活生生的人站出来用自己名声替结果兜底的 accountability。
屏幕内容无限过剩之后，碳基世界的真实在场感、手工温度和真人陪伴，反而会被推成终极奢侈品。
AI 能一秒渲染出最绝的晚霞，但它替不了你去吹晚风。

### 信息差和专业壁垒被推平，剩下的硬 gap 是人与人的社交

过去几十年，无数体面行业吃的是 information asymmetry 和专业资格筑起的墙。
懂代码的收不懂代码人的溢价，懂金融、法务、设计、跨境的靠学习门槛和行业黑话截留利润。
SOTA AI 像一台推土机，把检索成本、跨行翻译和初级执行一次性推平，你憋半个月的方案，对手拿 agent 跑一下午就能复刻八九成。

纸面技能和信息差同时归零，Jones 和 Tonetti 说的最终弱链条立刻浮出水面：人与人的社交，也就是 social graph、high-trust network 和 distribution。
AI slop 越泛滥，网上的假号和合成 demo 越廉价，真实的人际信任、线下交情、人情世故和攒局能力就越贵。
往后决定你能不能拿到好筹码的，大概率不在本地代码库里，而在通讯录里有多少靠谱真人愿意接你电话、信你人品、替你把资源推过来。

![后 AI 时代个体价值分流四象限矩阵](./fig-value-shift-matrix.png "按数字化程度与底层天赋信任密度划分的后 AI 时代价值分流矩阵（示意）。")

## 天赋杠杆反转：90% 多面手、ADHD 红利，以及身心健康

如果说前面的判断是在拆旧世界的墙，最后这两条决定了普通人到底怎么在新世界里站稳。

### 人类天赋变得极其重要，而且史诗级利好 ADHD

工业时代和前 AI 时代，社会奖励的是高度可训练的苦功。
坐得住冷板凳、按部就班刷题、十年如一日把某道单一垂直工序磨成肌肉记忆，天赋差点完全能靠熬时长补回来。

现在这套定价体系彻底倒挂了。
垂直领域里 80% 到 90% 的专精细节已经被模型打包吞掉，拼熬夜拼不过 GPU 集群，拼经验背不过百万 token 的上下文窗口。
剩下的分水岭全压在最难靠刷题练出来的底层天赋上：curiosity、跨界直觉、吸收陌生概念的认知带宽、提出好问题的品味，以及敢拍板敢下场的 high agency。

以后真没必要花五年从零死磕单一手艺。
杠杆率最高的打法，是花半天摸清一个陌生领域的皮毛、核心概念和验收边界，剩下 70% 以上的专业深度和脏活累活直接甩给 AI，让它把你硬抬到 90% 接近 expert 的交付水位。
就像我不用先去熬五年引擎和着色器，懂拆解和验收就能一个周日拉出 3A 游戏 demo。
过去被嫌弃“样样通样样松”的 generalist，瞬间翻身变成这个时代杠杆最高的超级多面手。

更暴论一点：后 AI 时代史诗级利好 ADHD。
ADHD 人群在旧工业职场里有多憋屈，大家都见过：坐不住工位、痛恨机械收尾、注意力到处跳、脑子里动不动同时开五个新坑、全靠多巴胺和兴趣驱动。
旧体系强迫所有人把自己训成听话的单线程 CPU，把乱序执行的大脑贴上缺陷标签。

今天剧本直接反过来了。
枯燥执行、繁琐文档和 boilerplate 全丢给后台并行跑着的 agents 吞掉，ADHD 天生自带的发散联想、极速上手、hyperfocus 爆发和多线程调度习惯，简直就是天选 Agent Orchestrator 的原生硬件。
以前死守一口枯井的单科专家最危险，井底最值钱的熟练度水位已经被模型淹没；脑子跳得快、敢开新坑、能用 AI 把五个领域拼出新物种的多面手，拿到了这个版本最大的 alpha。

![传统单科专家与 AI 时代多面手的杠杆反转图](./fig-specialist-vs-generalist.png "传统单科苦功专家与后 AI 时代跨界多面手的杠杆结构对照（示意）。")

### 一个人的精神健康和身体健康，大过一切一切

聊完宏大叙事、股票周期和天赋杠杆，最后落回最容易被丢掉的一条底线：一个人的精神健康和身体健康，大过一切一切。

模型迭代周期已经压缩到按月甚至按周，信息流里每天都是新发布、新 agent 和铺天盖地的 FOMO。
在这种频率里，靠熬夜压榨睡眠去和永不疲倦的算力肉搏，在数学上就是必输局；很多人还没等 AI 抢走饭碗，先在刷屏焦虑和精神内耗里把判断力耗干了。

身体健康是你扛住长周期波动的物理算力底座，精神健康是你避免在噪音里乱押注的防崩溃系统。
大风暴还在海面上蓄力，谁也拦不住它登陆；在防波堤垮掉之前，把体能练扎实、把神经系统护住、保持好奇心真刀真枪做点东西、多和信得过的真人吃几顿饭，潮水拍到岸上那天你才接得住这一轮大洗牌。
