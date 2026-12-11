---
title: "Agentic Robot 这一年：从规则拼接到后训练与编排闭环"
description: "按真实时间线复盘 2025 年底至 2026 年底 Agentic Robot 的演进：从 VLM 规则拼接、Opus 4.6、Skill Graph 粒度墙、小模型后训练（Gemma、RynnBrain、RoboBrain）、GPT-6 Astra 爆点，到 ICL、PEAR 与 Fast-RUA 驱动的四层闭环架构。"
date: 2026-12-11
series: notes
tags: [Agentic Robot, Robot-Use Agent, 具身智能, VLA, 策略蒸馏, 强化学习]
cover: ./cover.jpg
coverAlt: yusenthebot 的 2026 年 Agentic Robot 一线实战演进路径矩阵图
platforms: []
links:
  - label: "Anthropic (2026). Claude Opus 4.6."
    url: https://www.anthropic.com/news/claude-opus-4-6
    note: Anthropic 官方发布页
  - label: "Liang et al. (2022). Code as Policies: Language Model Programs for Embodied Control."
    url: https://arxiv.org/abs/2209.07753
    note: ICRA 2023 / arXiv
  - label: "Fu et al. (2026). CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation."
    url: https://arxiv.org/abs/2603.22435
    note: ICML 2026 / arXiv
  - label: "Xiao et al. (2026). ENPIRE: Agentic Robot Policy Self-Improvement in the Real World."
    url: https://arxiv.org/abs/2606.19980
    note: CoRL 2026 / arXiv
  - label: "Zhang et al. (2026). Playful Agentic Robot Learning."
    url: https://arxiv.org/abs/2606.19419
    note: arXiv
  - label: "Lu et al. (2026). ASPIRE: Agentic /Skills Discovery for Robotics."
    url: https://arxiv.org/abs/2607.00272
    note: arXiv
  - label: "Zhang, Kraska and Khattab (2025). Recursive Language Models."
    url: https://arxiv.org/abs/2512.24601
    note: arXiv
  - label: "BAAI RoboBrain Team (2025). RoboBrain 2.0 Technical Report."
    url: https://arxiv.org/abs/2507.02029
    note: arXiv
  - label: "Dang et al. (2026). RynnBrain: Open Embodied Foundation Models."
    url: https://arxiv.org/abs/2602.14979
    note: 阿里达摩院 / arXiv
  - label: "Li et al. (2026). RynnBrain 1.1: Towards More Capable and Generalizable Embodied Foundation Model."
    url: https://arxiv.org/abs/2607.17977
    note: 阿里达摩院 / arXiv
  - label: "Google DeepMind (2025). Gemini Robotics On-Device brings AI to local robotic devices."
    url: https://deepmind.google/discover/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/
    note: Google DeepMind 官方博客
  - label: "Hansen and Xu (2026). Introducing Gemini Robotics ER 2."
    url: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2/
    note: Google DeepMind 官方发布页
  - label: "Yang et al. (2026). Astranomy: An Empirical Study of GPT-6 Astra as a native robot policy."
    url: https://research.nvidia.com/labs/srl/projects/astranomy/index.html
    note: NVIDIA Research
  - label: "Anthropic (2026). Introducing Claude Fable 5.2 and Claude Mythos 5.2."
    url: https://www.anthropic.com/claude-fable-and-mythos-5-2
    note: Anthropic 官方发布页
  - label: "Chu et al. (2026). OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies."
    url: https://arxiv.org/abs/2610.02459
    note: arXiv
  - label: "Tang et al. (2026). Training Reasoning Models in Simulation to Natively Use Real Robots."
    url: https://arxiv.org/abs/2611.18562
    note: MIT Han Lab PEAR / arXiv
  - label: "Guo et al. (2026). Fast-RUA: Post-Training a Real-Time Robot-Use Agent."
    url: https://arxiv.org/abs/2612.06021
    note: arXiv
  - label: "Yao (2026). FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL."
    url: https://arxiv.org/abs/2612.13580
    note: arXiv
  - label: "Oh et al. (2026). FastOPD: On-Policy Distillation for Lightweight VLA Deployment."
    url: https://arxiv.org/abs/2610.02832
    note: arXiv
  - label: "Zhao et al. (2023). Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware."
    url: https://arxiv.org/abs/2304.13705
    note: RSS 2023 / ACT / arXiv
  - label: "Römer et al. (2025). Failure Prediction at Runtime for Generative Robot Policies."
    url: https://arxiv.org/abs/2510.09459
    note: FIPER / arXiv
  - label: "Xu et al. (2025). Can We Detect Failures Without Failure Data? Uncertainty-Aware Runtime Failure Detection for Imitation Learning Policies."
    url: https://arxiv.org/abs/2503.08558
    note: FAIL-Detect / arXiv
  - label: "Ye and Song (2026). Designing Robot-Use Agents (Waddle Labs at YC Paper Club)."
    url: https://www.youtube.com/watch?v=JPt21ArQ8Ec&t=1117s
    note: YC Paper Club 分享录像，文中三张图借鉴其骨架并结合我们的实践重构
  - label: "Robocurve (2026). Real-world evaluations of physical AI."
    url: https://robocurve.org/
    note: RoboDojo-RC 实机榜单与成本、时间统计
  - label: "Yusen (2026). Agentic Robot 之后，具身的下半场."
    url: https://yusenthebot.github.io/blog/posts/agentic-robot-next-half/
    note: 作者前序文章，讨论 System 2/1 演进、Runtime 工程与真机 RSI
---

回到 2026 年年初的时候，具身智能行业里融资最疯狂的两条线，一个是视觉-语言-动作模型（Vision-Language-Action，VLA）主导公司的最后一波热潮，另一个则是各种世界模型（World Model）和世界动作模型（World Action Model，WAM）。
那会儿无论团队原本做什么，几乎都在往世界模型和 WAM 上面靠，特别疯狂，根本几乎完全没有人在碰 Agentic Robot，或者说机器人使用智能体（Robot-Use Agent，RUA）。

我从 2025 年底、2026 年初就开始做分层的 Agentic Robot 系统。
最近又把 Waddle Labs 的 Hanming Ye 和 Yiding（Vincent）Song 在 [YC Paper Club 的分享](https://www.youtube.com/watch?v=JPt21ArQ8Ec&t=1117s) 完整拆解了一遍，发现他们从今年 1 月一路试错到现在，和我们团队踩过的坑、撞上的墙几乎一模一样。
在 [Robocurve](https://robocurve.org/) 的实机评测 RoboDojo-RC Tier 1 上，Waddle-1 靠一组大语言模型（Large Language Model，LLM）调用低层策略，在 120 次实机尝试里跑出了 81.4% 的平均分（代价也很诚实，公开数据约 \$2.46 一次、平均耗时 7.4 分钟）。
站到年底回头看，这一年为什么会从“没人碰 Agentic Robot”一路反转到今天 RUA 突然爆火，把我自己走过的时间线、Waddle Labs 的复盘以及这一年冒出来的代表性工作串在一起，整件事就会非常清楚。

![yusenthebot 的 2026 年 Agentic Robot 一线实战演进路径矩阵](./fig-roadmap.png "yusenthebot 的 2026 年 Agentic Robot 演进路径矩阵。")

## 2025 年底到 2026 年 2 月：规则拼接与 Opus 4.6 分水岭

最开始动手做的时候，大概在 2025 年底到 2026 年初，还在 [Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) 出来之前，那时候模型本身的具身推理能力真的很差。
我们能做的办法，就是把任务拆碎，做很多颗粒度非常细的小模型和原子动作，然后让视觉语言模型（Vision-Language Model，VLM）配合规则调度器去调用、去拼接。
这套东西做出来基本全靠规则硬粘，非常脆弱，现场物体稍微偏一点、光照变一点，整条链就断了。

Waddle Labs 1 月起步时碰到的也是同一批墙。
他们在分享里复盘了年初试过的三条线：第一条是让 Agent 像自动化科研一样写机器学习代码去训练 VLA，结果实机根本没法自己采数据，评估和场景重置（reset）全得靠人，闭环根本转不起来；第二条是让 LLM 写状态机和流程图交给机器人跑，运行时一遇变化就脆断；第三条是给抓取、导航这类基础原语让多个 Agent 在宿舍里协作，有成功也有失败，远谈不上稳定。
顺带提一句，后来学术界专门去补了第一条线的坑：[CaP-X（Fu et al., 2026）](https://arxiv.org/abs/2603.22435)用 12 个前沿模型实测出 Code-as-Policies 的表现高度依赖人工脚手架，并给出测试时计算扩展（CaP-Agent0）和可验证奖励强化学习（CaP-RL）；紧接着 [ENPIRE（Xiao et al., 2026）](https://arxiv.org/abs/2606.19980)在真机上硬生生补齐了自动复位与结果验证闭环，让编码智能体在机器人集群上自己迭代策略，把整理插针盒、系扎带这类灵巧任务的成功率刷到了 99%。

对我们自己的在线执行系统来说，第一个真正意义上的分水岭，是 2026 年 2 月 **Opus 4.6** 出来之后。
从那个时间点开始，模型能力真的变强了。
我不需要再去写非常非常多的规则，也不需要提前把小的 primitive 技能写死组合。
Opus 4.6 的推理能力已经足够让它直接读一个比较模糊的 prompt，再对照我们的 skill description file，自己去推理、自己做简单的技能组合。

![Opus 4.6 前后从规则拼接切换到推理组合的架构对比，以及开环细粒度串联的乘法衰减曲线](./fig-opus-shift.png "Opus 4.6 带来的组合范式切换与长链路乘法衰减（示意）。")

但实际跑下来，它的天花板也很快就摸到了。
对于抓取放置（pick and place）或者小范围的推动（push）和移动，这种步骤比较短、类似短思维链（Chain-of-Thought，CoT）的任务，组合起来效果还可以。
可一旦任务链条拉长，把颗粒度很细的技能一节一节串在一起，整体成功率立刻掉下来。
把这件事写成最直观的乘法模型就能看清原因：假设一个任务要串 $H$ 个步骤，第 $k$ 步单步成功率是 $p_k$，失败后靠闭环验证成功恢复的概率是 $r_k$，整条链的成功率（教学示意形式）是：

$$
P_{\mathrm{succ}}(H) = \prod_{k=1}^{H} \left(p_k + (1 - p_k)\, r_k\right).
$$

在开环拼接里（$r_k = 0$），哪怕每个细粒度技能都做到 $p_k = 0.90$，连续串 10 步成功率也会跌到 $0.90^{10} \approx 35\%$。
只有单步有验证、失败能恢复（例如 $r_k = 0.70$），10 步之后才能稳在 74% 附近。
中间我们也试过类似 [Code as Policies（Liang et al., 2022）](https://arxiv.org/abs/2209.07753)的做法，让模型现场写控制代码，但有两个很现实的问题：第一是太慢，第二是物理世界里的试错成本太高，写错一行代码机械臂可能直接撞上去。

## 2026 年 4 到 5 月：运行时 Skill Graph 与粒度困境

既然现场写代码既慢又贵，后面我们就设计了更结构化的方案，比如“Skill as Policy”的思路：不再让 Agent 实时去写底层控制代码，而是让它在运行时根据新任务，实时把原子技能组织成一张 **Skill Graph**，然后执行引擎照着这张图去跑。
在具体工程里，我们把语义顺序和物理可执行性彻底拆开：上层用场景无关的 SubGoal 和 Skill Graph 决定逻辑顺序，中层用带前置条件与后置效果的 Contract 实时核对环境状态，底层再去绑定具体执行器。

2026 年 4 到 5 月那会儿，这套 Skill Graph 架构其实跑出了一个比较不错的效果。
但做深了以后，问题同样很扎手：
1. 整体跑起来依然偏脆弱，长程里一个环节没对齐就会卡住。
2. 原子技能本身的设计和边界封装，实际上是一件极其费人力的活。
3. 当时整套接口还是偏传统机器人学为主（逆运动学、传统抓取、导航），我们那段时间并没有把传统抓取 skill 和 VLA、WAM 的通路真正打通。

![运行时 Skill Graph 与传统原语和 VLA 之间的接口断口，以及 Skill 粒度两难曲线](./fig-skill-granularity.png "运行时 Skill Graph 接口断口与 Skill 粒度权衡（示意）。")

看 Waddle Labs 的复盘会发现，他们在 3 到 4 月几乎撞上了同一堵墙。
他们当时搭了一套 `Primitives -> Skills -> Program` 的三层架构，想通过带前置条件与预期效果的 Python Skill 库来摊销推理成本、顺便定位失败（比如先在翻包装袋任务里写出翻转技能，再复用到折毛巾和折衣服）。
可他们很快发现 **Skill 的粒度根本没法选**：
- 如果 Skill 切得很简单，Coding Agent 现场重写一遍同样很快，根本省不下多少推理开销。
- 如果 Skill 做得很复杂、把细节写死，就严重依赖旧场景的物体几何和动作顺序，换个环境根本套不上去。
- 等 Skill 库越攒越臃肿，团队不得不在 prompt 里塞进极长的附录，专门教 Agent 怎么查、怎么用、怎么新增 Skill。

他们跟同期做探索型 Skill 库的两篇论文作者聊过，发现大家碰到的完全是同一个坑。
一篇是 [Playful Agentic Robot Learning（Zhang et al., 2026）](https://arxiv.org/abs/2606.19419)，让多智能体团队（RATs）在没有任务指令的 play-time 自己出题练习、沉淀代码技能库，测试时在 LIBERO-PRO 和 MolmoSpaces 上分别比 CaP-Agent0 提升了 20.6 和 17.0 个百分点；另一篇是 [ASPIRE（Lu et al., 2026）](https://arxiv.org/abs/2607.00272)，把多模态执行轨迹接回编码智能体做进化式调试与技能积累，搭配 Claude Opus 5.5 在 80 项 LIBERO-Pro 任务上跑出了 99% 的平均成功率，在未见长程任务上把零样本成功率从 4% 提到 31%。
这些工作证明技能沉淀有效，但只要走“预先写死成显式代码库”的路，库一大起来维护成本和跨场景脆断就躲不掉。

## 2026 年 6 到 7 月：萌生“后训练小模型”的思路

到了 2026 年 6、7 月份，我们开始琢磨另一件事：能不能直接拿开源小模型（比如当时像 Qwen 3.5 这类比较小的模型）去做后训练（post-training），专门给它补齐物理理解、3D 几何理解以及操作的整体能力？
当时因为算力、实验室资源等各种现实原因，这件事我们没能立刻铺开做；而且说实话，那个时间点开源小模型本身的基座能力也确实还不够。
但这个想法一直留在我心里。

回头看，那段时间外部其实已经有不少大团队顺着完全相同的直觉往前冲，而且跑出了非常扎实的一批代表性工作：

![从 Qwen 与 Gemma 轻量基座注入 3D 几何、接触点与物理规划能力到 2026 年代表模型的谱系图](./fig-small-models.png "轻量基座向具身物理大脑与端侧模型演进的代表工作（示意）。")

- **Google DeepMind（Gemma / Gemini Robotics 路线）**：[Gemini Robotics On-Device](https://deepmind.google/discover/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/) 基于轻量高效的 **Gemma** 技术栈，专门把通用灵巧操作能力压到机器人本地端侧离线运行，大幅压低网络与推理延迟，还能靠少量演示快速适配双臂与人形等不同本体；顶层则用 [Gemini Robotics ER 2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2/) 承担连续视频理解、任务进度跟踪、异常发现与多机协作。
- **阿里达摩院（RynnBrain 路线）**：2026 年 2 月开源的 [RynnBrain 1.0（Dang et al., 2026）](https://arxiv.org/abs/2602.14979)给出 2B、8B 稠密和 30B-A3B MoE 三档基座，统一第一视角理解、时空定位与物理感知规划，并衍生出导航、规划和 VLA 后训练版本；7 月推出的 [RynnBrain 1.1（Li et al., 2026）](https://arxiv.org/abs/2607.17977)进一步覆盖 2B、9B 和 122B-A10B，直接在 2B 和 9B 小模型里补进了原生 3D 定位（3D grounding）与接触点预测（contact-point prediction），它的跨本体 RynnBrain-VLA 已经落到 Unitree G1、Astribot-S1 和天机五指灵巧手上。
- **智源研究院 BAAI（RoboBrain 路线）**：[RoboBrain 2.0（BAAI RoboBrain Team, 2025）](https://arxiv.org/abs/2507.02029)用 7B 和 32B 两种异构视觉语言架构，把可供性（affordance）预测、空间指代、轨迹预测和长程场景图闭环更新统一到了一套开源基座里。

这一波小模型具身后训练非常有意义：它们证明物理直觉和 3D 空间理解完全可以灌进几 B 到几十 B 参数的小模型里，不用事事指望云端巨无霸。

## 2026 年秋：GPT-6 Astra 登场，Agentic Robot 真正引爆

紧接着，整个行业迎来了 2026 年最重要的一个时间点：**GPT-6 Astra** 发布了（同期还有 Anthropic 的 [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)）。
你得把 Astra 放回当时的产业大背景里看，才能理解它为什么瞬间引爆了全场。
到那个时间点，年初融资最猛的那几条路已经明显碰壁了：先不说 WAM 这个东西在我看来根本就不 work，World Model 也几乎很难真正上真机，至于 VLA，这一年下来也可以说是没有什么实质性突破。

结果大家拿到 GPT-6 Astra 之后，直接让它去跑 Direct 模式：不再只让这个顶层 VLM 拆高层任务，而是直接让它看着画面输出机器人对应的末端位姿或关节角度，直接上手操作机器人干活。
一下子，在那些不看任务耗时的复杂操作 benchmark 上，Astra 把各种 WAM 也好、VLA 也好，全都刷下去了。

![GPT-6 Astra 的 Direct 与 Hybrid 控制路径对比，以及 Astranomy 在 RoboDojo 与 RoboLab 上的实测成功率对照](./fig-astra-shift.png "GPT-6 Astra 双控制路径与 Astranomy 实测对照。")

当然，真正在系统工程里用过就会发现，Direct 也不是通吃一切。
NVIDIA Research 的 [Astranomy](https://research.nvidia.com/labs/srl/projects/astranomy/index.html) 给了一组特别值得细读的对照数据：在 RoboDojo 的 10 项双臂复杂任务里，先由 $\pi_{0.5}$ 出候选轨迹、再让 Astra 审查或局部修正的 Hybrid 模式拿到 48% 成功率（平均分 62.60），明显高于 Direct 模式的 26%（平均分 37.81），而且 Hybrid 全程里 Astra 只修改了 14.4% 的步数，剩下 85.6% 直接沿用底层 VLA 的运动先验；可反过来，在 RoboLab 的 10 项单臂任务上，Direct 模式拿了 49/50（98%），反超了 Hybrid 的 46/50（92%）。

Astra 非常非常大的一个缺点，就是它非常非常非常慢。
我们自己拿 Astra 跑一个简单的 Push-T 任务，硬生生花了一个小时。
单次推理延迟摆在那里，面对富接触连续操作，过期的观测甚至会让原本正确的判断变成错误动作。
但在旧路线集体卡壳的当口，Astra 直接把通用模型操作机器人的能力上限捅穿了，这就是 Agentic Robot 真正的大爆点。

## 2026 年秋末至今：ICL 兴起与 RUA 后训练爆发

再经过几个月的迭代，快进到现在（2026 年底），整个方向沿着两条线同时跑通了：一条解决“经验怎么复用”，另一条解决“怎么把极慢的大模型变快”。

### 从死脚本转向 In-Context Learning（Rollout Context）

Waddle Labs 跳出 Skill 粒度困境的做法很干净：不再逼着 Agent 把经验提前总结成写死的 Python 脚本，而是直接把之前试错并成功的原始轨迹（rollout trace）丢进下一个 Agent 的上下文窗口里。
他们演示过一个例子：仿真机械臂想抓靠在托盘边缘的圆柱，折腾半天找到“先倾斜夹爪、再从侧面夹住”的办法；把这条原始 rollout 直接塞给另一个 Agent 后，它在仿真变体里马上复用了侧夹策略，搬到真机抓蓝笔时也主动倾斜夹爪去侧夹（虽然那次没夹起来，但策略迁移意图非常明显）。

这样做高明的地方在于，**不用在写脚本的时候提前猜该固化到哪一层抽象**，而是把决定权推迟到运行时，让 Agent 根据当前现场自己决定是抄那段代码、抄局部动作，还是只借用“贴边就换角度接近”这条高层思路。
参考 [Recursive Language Models（Zhang et al., 2025）](https://arxiv.org/abs/2512.24601)的思路，接下来真正的开放问题变成了上下文库 $\mathcal{C}_t$ 怎么检索：靠向量检索、靠独立检索 Agent，还是让执行任务的机器人 Agent 自己去翻库。

### OpenRUA、PEAR、Fast-RUA 与 FlashRUA：把“慢”彻底撬开

另一条线就是这波突然爆火的 Robot-Use Agent（RUA）以及小模型后训练。
几篇年底接连放出来的代表工作，把这条路径的拼图一块一块补齐了：

- **零抽象基线 - [OpenRUA（Chu et al., 2026）](https://arxiv.org/abs/2610.02459)**：干脆拆掉所有花哨的定制脚手架，只给编码智能体开一个 ROS 2 原生终端和文档，把感知当文件 I/O、把操作当写控制脚本。配 Claude Opus 5，它在 CaP-Bench 零样本拿到 99.0%、LIBERO-PRO 拿到 87.0%，而且在 96.80% 的回合里自发写出读取传感器做度量计算的程序，在 50.13% 的回合里自己写出闭环反馈控制代码。
- **纯仿真原生 RL 后训练 - [PEAR（Tang et al., 2026）](https://arxiv.org/abs/2611.18562)**：MIT Han Lab 搭了专门的引擎，完全在仿真里用 Robot-Use RL（RURL）后训练一个 27B 开源推理模型，一条人类演示都不用。结果 LIBERO 成功率直接从基座的 1.6% 拉到 74.4%；在熟悉场景换新任务的 LIBERO-Pro 上拿到 57.4%，而人类演示微调的 $\pi_{0.5}$ 只有 0.75%；更关键的是零样本迁移到真机双臂有 60% 成功率（基座 0%），且在 9 项通用推理、编码和视觉基准上完全没退化。
- **亚秒级实时开源 RUA - [Fast-RUA（Guo et al., 2026）](https://arxiv.org/abs/2612.06021)**：直击延迟痛点，先给开源 Qwen 模型挂上专用 3D 感知工具（省去大模型花海量 token 手算相机内外参），再用精简推理轨迹做 SFT，最后进仿真跑 RL。单次工具调用直接压到 **1 秒以内**；LIBERO 上跑 30 轮 RL（约 10 小时）就达到 88.76%，超过 GPT-6 Astra 的 80.6% 参考线；未见的 RoboLab 基准零样本也从基座 20.0% 一路升到 SFT 后 42.1%、RL 后 50.8%，并在长程真机任务上实时运行。
- **动作队列与毫秒级抢占 - [FlashRUA（Yao, 2026）](https://arxiv.org/abs/2612.13580)**：把低层动作和视觉停止条件解耦，旁路挂一个 1-token 的三态 Quick Spotter（GO / PASS / ABORT）加 0 ms 接触反射，把动作打包成可随时打断的多阶段队列，再用队列级 RL 训本地 7B 规划器。免训练就能把实物汉诺塔的大模型唤醒次数从 82 次压到 5 次（快了 5.60 倍），把本地 7B 规划器在未见随机布局上的零违规成功率从 0% 拉到 50.0%（贪婪解码）和 66.7%（采样解码）。

把 PEAR、Fast-RUA 和 FlashRUA 的训练目标揉在一起看，开源小模型 $\pi_\theta$ 的后训练逻辑非常统一（下式为综合三者思路的示意目标）：

$$
J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}\!\left[R_{\mathrm{task}}(\tau) - \lambda_{\mathrm{tok}}\, L_{\mathrm{tok}}(\tau) - \lambda_{\mathrm{wake}}\, N_{\mathrm{wake}}(\tau)\right] - \beta\, D_{\mathrm{KL}}\!\left(\pi_\theta \,\|\, \pi_{\mathrm{ref}}\right).
$$

其中 $R_{\mathrm{task}}(\tau)$ 是环境原生的可验证成败奖励，$L_{\mathrm{tok}}(\tau)$ 和 $N_{\mathrm{wake}}(\tau)$ 分别约束推理长度与慢模型唤醒次数，KL 正则项保证后训练之后不把基座原本的通用能力训坏。

### 泛化与速度曲线：蒸馏、推高前沿与轻量 OOD 升级

Waddle Labs 用一张“泛化-速度”曲线总结过四种执行形态：`LLMs / VLAs`、`VLM Code as Policy`、`Specialist Policies` 和 `Deterministic Code`。
按他们的话说，最有意思的在于沿曲线双向移动：向下靠 **Distillation（蒸馏）** 提速，向上靠 **Escalation（升级）** 兜底。
但结合今年底的新进展，我在这张重构图里额外加了第三条核心箭头：**开源小模型后训练（PEAR / Fast-RUA / FlashRUA）正在把整条前沿曲线直接往右上方推**，在保持高泛化的同时把延迟打进亚秒级。

![重构版泛化与速度权衡曲线，包含小模型后训练推高前沿、向下蒸馏提速与向上 OOD 升级，右侧为预测编码告警与热交接机制](./fig-generalization-speed.png "重构版泛化-速度演化路径与轻量 OOD 热交接（示意）。")

向下蒸馏这边，无论是 Waddle Labs 夏天在实机上让 Agent 自练习采乐高积木轨迹去训 [ACT（Zhao et al., 2023）](https://arxiv.org/abs/2304.13705)快策略，还是 [FastOPD（Oh et al., 2026）](https://arxiv.org/abs/2610.02832)用流映射在策略蒸馏把 VLA 压到 2 步推理（LIBERO 上保留 $\pi_{0.5}$ 约 84% 表现、推理延迟降低 78.1%，并把 MolmoAct2 蒸馏小策略部署到了真机），本质都是在最小化快策略 $\pi_\phi$ 拟合智能体或教师轨迹库 $\mathcal{D}_{\mathrm{agent}}$ 的动作块损失：

$$
\mathcal{L}_{\mathrm{distill}}(\phi) = \mathbb{E}_{(o_t, q_t, \mathbf{a}_{t:t+h}) \sim \mathcal{D}_{\mathrm{agent}}}\!\left[\ell\!\left(\pi_\phi(o_t, q_t),\, \mathbf{a}_{t:t+h}\right)\right].
$$

向上升级这边，关键坑在于绝对不能让慢大模型逐帧盯着快策略，否则闭环频率会被最慢的模型锁死。
Waddle Labs 演示了用预测编码在快策略旁做轻量分布外（Out-of-Distribution，OOD）估计：拿快策略第 $l$ 层时刻 $t$ 的内部特征 $z^{(l)}_t$ 和动作 $a_t$ 预测 $t+k$ 步的特征 $\hat{z}^{(l)}_{t+k}$，等执行到对应时刻再和真实特征做差，跨层平均成惊奇度 $S_t$（按演讲幻灯片归纳）：

$$
S_t = \frac{1}{L} \sum_{l=1}^{L} \left\| \hat{z}^{(l)}_{t+k}\!\left(z^{(l)}_t, a_t\right) - z^{(l)}_{t+k} \right\|_2, \qquad \mathrm{Alarm}_t = \mathbb{I}\!\left[S_t > \tau\right].
$$

一旦 $S_t$ 越过阈值 $\tau$ 触发 Alarm（学术界同类工作还有 [FIPER（Römer et al., 2025）](https://arxiv.org/abs/2510.09459)与 [FAIL-Detect（Xu et al., 2025）](https://arxiv.org/abs/2503.08558)），系统立刻做热交接（Warm Handoff），把控制权交给顶层大模型把状态救回来，再交还给快策略。

## 我看好的终局架构：四层合流的完整闭环

Waddle Labs 演讲最后有一句话我很赞同：大家平时只说 software，不会说 agentic software；未来也不会有一个和 VLA、WAM 或经典规划对立的“Agentic Robotics”，只有 Robotics 本身，而 Agent 站在**编排层**，把 VLA、传统控制和专用策略统筹起来。
这也和我前一篇[《Agentic Robot 之后，具身的下半场》](https://yusenthebot.github.io/blog/posts/agentic-robot-next-half/)里的判断完全对得上：模型层能接过去的职责就让它接过去，真正能跑进真实物理世界、长期不出事的，一定是一套完整协同的工程系统。

从我自己的角度看，下面这套四层合流的系统最有前景、最有未来：

![顶层 RUA 与 ICL、后训练小模型中枢、Skill Graph 与 Runtime 以及真机执行和 OOD 监测的四层闭环系统框图](./fig-architecture.png "面向真机的四层 Agentic Robot 编排与演化闭环（示意）。")

1. **顶层 Robot-Use Agent + In-Context Learning**：负责最难的长程拆解、陌生场景探索和异常接管，同时把历史上跑通或踩坑的 rollout 沉淀进上下文库 $\mathcal{C}$，运行时按需检索复用，不再把所有经验提前写死成脆弱脚本。
2. **蒸馏 + 后训练小模型中枢（核心发力点）**：把 frontier 大模型的推理能力和 robot-use 能力蒸馏、后训练进开源小模型（结合 PEAR、Fast-RUA、FlashRUA 的仿真 RL 与精简推理），挂载专用 3D 感知工具，并且**让这个小模型可以直接调用底层的 VLA 和快策略**，把常规决策延迟压进亚秒级。
3. **精巧的 Skill Library / Skill Graph + 稳健 Runtime**：不再像年初那样穷举海量细粒度手工规则，而是只沉淀真正高复用、边界清晰的技能契约（Contract），用一套稳健的 Runtime 同时打通底层 VLA 与经典机器人学模块（SLAM、导航、避障、逆运动学），把坐标系对齐、有界末端位姿（bounded EEF）、执行 ACK、超时判定与环境原生成功验证管死。
4. **真机执行与双向持续进化**：常规高频任务由小模型、VLA 与经典控制器跑在低延迟快通路上，跑出来的好轨迹持续回流做策略蒸馏（ACT / FastOPD）和后训练；旁路的轻量 OOD 监测（预测编码或 Quick Spotter）一旦告警，马上热交接回顶层 RUA 兜底，并把这次异常和恢复过程记进上下文库。

把今年各条线最核心的实测结果摆在一张表里，也能一眼看清这套拼图里每一块目前真实走到了哪里（所有数字均取自对应论文原文或公开评测页，仿真与真机口径分开标明）：

| 代表工作 | 层级与核心做法 | 评测环境 | 公开实测结果与条件 |
| --- | --- | --- | --- |
| Waddle-1 ([Robocurve](https://robocurve.org/)) | 多 LLM 编排底层策略 | 真机 RoboDojo-RC | 120 次均分 81.4%；约 \$2.46/次、7.4 分钟/次 |
| GPT-6 Astra ([Astranomy](https://research.nvidia.com/labs/srl/projects/astranomy/index.html)) | Direct 与 Hybrid 策略 | 仿真 RoboDojo / RoboLab | 双臂 Hybrid 48% 对 Direct 26%（改 14.4% 步）；单臂 Direct 49/50 对 46/50 |
| [ENPIRE (2026)](https://arxiv.org/abs/2606.19980) | 自动复位与验证闭环 | 真机单机与集群 | 编码智能体自主迭代，插针盒、系扎带等达 99% |
| [ASPIRE (2026)](https://arxiv.org/abs/2607.00272) | 轨迹诊断 + 进化 Skill 库 | LIBERO-Pro / 真机 | 配 Opus 5.5 80 项达 99%；未见长程 31% 对基线 4% |
| [OpenRUA (2026)](https://arxiv.org/abs/2610.02459) | 零抽象 ROS 2 终端 | CaP-Bench / LIBERO-PRO | 配 Opus 5 零样本 99.0% / 87.0%；96.80% 回合自写感知代码 |
| [PEAR (2026)](https://arxiv.org/abs/2611.18562) | 27B 开源纯仿真 RURL | LIBERO / 真机双臂 | LIBERO 1.6% → 74.4%；LIBERO-Pro 57.4% 对 $\pi_{0.5}$ 0.75%；真机零样本 60% |
| [Fast-RUA (2026)](https://arxiv.org/abs/2612.06021) | Qwen + 3D 工具 + SFT/RL | LIBERO / RoboLab / 真机 | 工具调用 < 1 秒；LIBERO 30 轮 RL 88.76%；RoboLab 20.0% → 50.8% |
| [FlashRUA (2026)](https://arxiv.org/abs/2612.13580) | 1-token Spotter + 7B 队列 RL | 仿真与实物汉诺塔 | 免训练唤醒 82 → 5 次（快 5.60 倍）；7B 未见布局 0% → 50.0% |
| [FastOPD (2026)](https://arxiv.org/abs/2610.02832) | 流映射在策略蒸馏 VLA | LIBERO / RoboTwin / 真机 | 2 步保留 $\pi_{0.5}$ 约 84%，延迟降 78.1%；真机部署 MolmoAct2 学生 |

## 写在年底：还没解决的硬骨头

2026 年走完，Agentic Robot 已经从年初无人问津的小众尝试，变成了整个具身智能最清晰的工程主线。
但我们自己做系统的人最清楚，Demo 好看、高预算刷出高分，离 24 小时稳定跑在真实场景里还有几道硬坎没跨过去：

1. **Context 库越攒越大之后怎么检索、怎么忘**：Rollout Context 在小规模演示里很惊艳，可一旦真机跑了几个月攒出上万条轨迹，怎么在亚秒级预算里召回真正能迁移的片段、不被过时的失败轨迹带偏，目前还是开放问题。
2. **后训练小模型什么时候该调 VLA、什么时候该走经典控制**：把 VLA 和传统原语接进同一个 Runtime 只是第一步，真正难的是让后训练小模型准确判断当下属于几何刚体问题还是富接触灵巧操作。
3. **OOD 告警的误报、漏报与交接安全**：预测编码和 Quick Spotter 给出了极轻量的方向，但真机上漏报一次可能就撞毁工位，误报太多又会退化回慢模型，这套阈值校准和交接延迟还缺大规模实机统计。
4. **物理世界的无人值守复位**：无论是离线自动迭代还是现场持续学习，只要机器人摔倒或零件卡死还得靠人走过去摆正，真正的规模化复利就还没开始。

如果说 2026 年证明了“用 Agent 编排机器人、再用后训练小模型把延迟打下来”这条路彻底走得通，那 2027 年拼的就是谁能把这套四层闭环真正跑稳，让一台部署出去的机器人过完几个月，靠自己从真实环境里多学会一批新技能。
