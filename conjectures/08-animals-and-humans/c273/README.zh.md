[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VIII 章：动物与人类生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/273)

# 猜想 #273：人类缺失的五个内耳毛细胞基因可能在其他哺乳动物中反复共同丢失

<sub>英文原题：Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals</sub>

> **哺乳动物毛细胞基因丢失** — 小鼠保留了全部五个内耳毛细胞基因，而新大陆豪猪、袋鼬以及两种亲缘关系较远的蝙蝠则各自丢失了其中至少三个。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#273`（`c273`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VIII 章：动物与人类生物学（Animal and human biology） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | 基因进化, 信号传导与生理学 |
| **数据模态** | 动物, 进化, 基因与 RNA, 基因组, DNA 测序读段, 单细胞数据, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 6 个数据来源（9 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gene gain and loss · Gene loss · Neuroscience · Mammals · Evolutionary genomics · Inner-ear hair-cell biology · gene loss · vestibular hair cells · cilia · Placental mammals; mouse inner ear</sub>

## 成立意义

听觉和平衡觉依赖于内耳中的感觉毛细胞，然而人类却丢失了小鼠在这些细胞中表达的若干基因。以往对这些基因丢失的研究大多是逐个进行的，而非将其视为共同丢失的基因集合。如果这一猜想成立，那么这些基因在其他哺乳动物中的反复共同丢失将表明它们构成一个功能集合。该集合可能代表了一个小型基因调控程序，而部分演化支系在演化过程中不再需要它。如此一来，同一种感觉细胞类型在不同哺乳动物中可能会使用不同的基因库。

## 摘要

基因组比较已经记录了人类 <sup>[[1]](#ref-1)</sup> 及其他哺乳动物 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup> 中的大量基因丢失事件。系统发育谱分析能够根据共同丢失推断共同功能，但以人类蛋白质为起点的检索会遗漏人类本身缺失的基因 <sup>[[4]](#ref-4)</sup>。对 447 种胎盘哺乳动物比对基因组的分析现已表明，五个此类基因（<i>KIF28</i>、<i>OFCC1</i>、<i>LRRC77</i>、<i>E230025N22Rik</i> 和 <i>Gm32742</i>）经常在相同的谱系中发生丢失，另有第六个基因 <i>TMEM274</i> 与之呈较松散的关联（图 1a）。在这六个基因中，69% 的丢失事件与至少另外三个基因的丢失同时发生；相比之下，在人类丢失基因的未匹配随机对照集合中，这一比例最高仅为 55%（图 1b）。该比对之外的基因组也在一定程度上重现了这一模式。这五个基因还共有相同的表达部位：在小鼠 RNA-seq 数据中，它们各自在前庭毛细胞核中的表达量均比邻近细胞富集 14 至 26 倍（图 1c）。因此，这五个毛细胞基因可能在多个哺乳动物谱系（主要是胎盘哺乳动物）中反复共同丢失。

## 概览主图

![图中展示了小鼠内耳毛细胞中表达的五个基因，在人类中全部被划叉标记为丢失，在象类、犀牛、穿山甲、喙鲸、蝙蝠科蝙蝠、睡鼠和更格卢鼠中也大多被划叉标记；下方柱状图显示 69% 的丢失为共同丢失，而人类丢失基因的未匹配随机对照最高为 55%、随机基因集最高为 39%、按共同丢失筛选的对照组最高可达 92%，且这五个基因在小鼠前庭毛细胞中富集 14 至 26 倍。](figure.svg)

人类丢失的五个小鼠毛细胞基因可能在其他哺乳动物中共同退化。(a) 小鼠毛细胞表达全部五个基因（箭头和波浪线代表 RNA）。在计入关联较松散的第六个基因 <i>TMEM274</i> 后，七个非灵长类谱系各自丢失了（叉号表示）六个基因中的至少四个。虚线表示推测的共同退化。(b) 在 447 种胎盘哺乳动物中，这六个基因全部 104 次丢失事件中有 72 次（69%）为共享丢失（共同丢失），即同一谱系还同时丢失了其余五个基因中的至少三个。最佳随机对照集（灰色柱）在人类丢失基因（未匹配）中达到 55%，在毛细胞或纤毛基因中达到 39%。然而，经检索优化的最佳对照集（即像这六个基因一样按共同丢失选出的对照组）达到了 92%，因此选择偏差可能解释了相对于随机集合的高出部分。(c) 相对于邻近细胞（设为 1），小鼠前庭毛细胞核中的 RNA 富集倍数分别为：<i>OFCC1</i> 26 倍、<i>LRRC77</i> 23 倍、<i>KIF28</i> 20 倍、<i>E230025N22Rik</i> 17 倍、<i>Gm32742</i> 14 倍，以及 <i>TMEM274</i> 约 4 倍。

## 计算证据

### 证据 1：447 种胎盘哺乳动物的比对基因组表明，这五个毛细胞基因与 <i>TMEM274</i> 共同丢失的频率高于随机基因集。

研究人员在比对基因组中扫描了倾向于在相同谱系中丢失的基因。该扫描识别出了人类缺失的五个核心基因（<i>KIF28</i>、<i>OFCC1</i>、<i>LRRC77</i>、<i>E230025N22Rik</i> 和 <i>Gm32742</i>）以及关联较松散的第六个基因 <i>TMEM274</i>。如果某谱系同时丢失了其余五个基因中的至少三个，则其中单个基因的丢失即计为一次共同丢失。按此定义，104 次丢失中有 72 次（69%）为共同丢失，而在毛细胞或纤毛轴丝基因的随机集合中，这一比例最高仅为 39%。即使是人类丢失基因的随机集合，最高也仅达到 55%，且按各基因丢失广度进行匹配后差异甚微（最高 57%）。作为已知共调控程序基准的牙釉质基因也表现出类似的共同丢失率（中位数 73%，最高 87%）。由于 104 次丢失中有许多发生在灵长类中，因此研究人员在排除该类群后重复了比较分析。此时六个基因的共同丢失率降至 58%，但仍高于随机毛细胞或轴丝基因集（最高 49%；图 2）。在发生任意基因丢失的 22 个非灵长类谱系中，有 7 个（象类、睡鼠、更格卢鼠、蝙蝠科蝙蝠、犀牛、穿山甲和喙鲸）丢失了六个基因中的至少四个（图 1a）。因此，这些核心基因可能在胎盘哺乳动物中多次共同丢失。

![柱状图显示在 447 种胎盘哺乳动物中，五个毛细胞基因与 TMEM274 的丢失事件中有 69% 为共同丢失，而随机毛细胞或轴丝基因集最高为 39%，人类丢失基因的未匹配随机集最高为 55%；排除灵长类后，该比例为 58% 对比最高 49%。](figures/ev-coloss-chart.svg)

五个核心毛细胞基因与 <i>TMEM274</i> 共同丢失的频率高于随机基因集中的基因，尽管选择偏差可能解释了这一高出部分。共同丢失是指在缺失某集合六个基因中至少四个的谱系中发生的基因丢失（叉号）。在 447 种胎盘哺乳动物中（上方），这些基因 69% 的丢失为共同丢失。随机对照集在人类丢失基因（未匹配）中最高达到 55%，在毛细胞或轴丝基因（按丢失次数匹配）中最高达到 39%。在排除灵长类后（下方），这六个基因达到 58%，而随机毛细胞或轴丝基因最高为 49%。

> **局限性与注意事项（Limitations）**：选择偏差可能解释了相对于随机集合的高出部分，因为这些基因正是在同一比对中按共同丢失挑选出来的。一些以同样方式挑选的对照集得分甚至高于这六个基因，共同丢失率最高可达 92%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：447 种哺乳动物基因组比对；GENCODE 注释；定年哺乳动物系统发育树
- **输入（Inputs）**：以 hg38 为参考的 447 种哺乳动物 Cactus 比对（Zoonomia 及 Kuderna 2023 基因组）、GENCODE v44 编码基因与单一假基因的外显子，以及定年哺乳动物系统发育树（Upham 2019）。对照基因池包括毛细胞基因、轴丝基因、牙釉质基因、背景基因及人类丢失基因。
- **方法（Method）**：使用经已发表的一对一直系同源基因校准的自定义程序 <sup>[[2]](#ref-2)</sup>，通过 Fitch 重建和三状态 Dollo 模型判定基因丢失。判定丢失需要至少 0.9 的后验概率以及两个失活突变，或在整个演化支中均缺失。识别这六个基因的扫描属于探索性分析，未使用表达数据。共同丢失要求在共享某一丢失事件的物种中至少有一半满足条件。随机毛细胞和轴丝基因集按丢失次数进行匹配，而人类丢失基因的随机集则采用未匹配或同时按丢失次数与缺失各基因的物种比例进行匹配。检索优化对照集通过爬山算法进行优化。受影响谱系中其他毛细胞基因的超额丢失则相对于匹配基因进行衡量。
- **输出（Outputs）**：按丢失事件和独立谱系统计的各基因集共同丢失率、各基因池的最高随机得分与检索得分，以及共享该丢失模式的其他基因。

</details>

### 证据 2：原始测序读段支持绝大多数失活突变，且比对之外的哺乳动物基因组部分重现了共同丢失现象。

研究人员对照来自 28 个谱系（其组装基因组均显示至少三个基因丢失）的原始测序读段，核查了五个核心基因和 <i>TMEM274</i> 中的突变。原始读段支持了 520 个失活突变中的 476 个（92%）。由于这些基因最初是从上述比对中筛选出来的，因此研究人员在比对之外的 109 个非灵长类长读长基因组中对其共同丢失进行了重新检验。在尚未丢失这些基因的演化支之外的 84 个基因组中，有 13 个新谱系丢失了任意核心基因，其中 4 个谱系（新大陆豪猪、袋鼬以及两种亲缘关系较远的蝙蝠）丢失了至少三个。相比之下，按匹配随机基因预期仅会出现 0.7 个此类谱系（<i>P</i> = 0.009），或在另一项单独计数中，对于人类丢失或仅见于小鼠的基因，预期仅约 1 个（<i>P</i> = 0.03）。然而，发生共同丢失的受影响谱系比例从比对属中的 54% 下降到了长读长基因组中的 31%。作为对比，在比对中针对共同丢失进行优化的 62 个检索对照集中，这一比例从 27% 暴跌至仅 5%。在这 4 个发生共同丢失的谱系中，核心基因加上 <i>TMEM274</i> 和 <i>Gm9195</i>（另一个人类丢失的毛细胞基因）失活拷贝中的氨基酸替换速率加速了约四倍。其他失活基因也表现出这种选择压力放松的迹象（加速二至四倍），而由另外 240 个毛细胞基因组成的基因池则未出现此现象。因此，尽管未必针对其中每一个个体基因，这一基因池作为一个整体在核心基因退化期间似乎仍处于选择约束之下。

> **局限性与注意事项（Limitations）**：共享丢失并不一定意味着共同退化，因为某些谱系是分步丢失这些基因的。在将近缘有袋类合并统计后的 569 个物种中，胎盘哺乳动物之外的 78 次丢失中仅有 14 次为共同丢失，低于 25% 的拒绝基线。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：哺乳动物基因组组装；人类参考基因组；GENCODE 注释
- **输入（Inputs）**：来自 28 个谱系的基因组组装与原始测序读段。比对之外属的 109 个长读长基因组集合、另外 132 个哺乳动物属的调查数据，以及胎盘哺乳动物之外 539 个有颌脊椎动物物种的基因组。人类 hg38 和 T2T-CHM13 v2.0（GCA_009914755.4）、九个长读长猿类基因组组装、GENCODE v44 转录本以及 GENCODE vM39 小鼠蛋白。
- **方法（Method）**：利用第二种基因丢失判定程序对基因组组装中的核心基因和 <i>TMEM274</i> 进行评分，并对照原始读段核查突变。长读长基因组使用另一种判定程序进行评分，并相对于全基因组水平测定各基因组的氨基酸变化速率。在比对之外，共同丢失定义为在一个谱系中丢失至少三个基因。使用 tblastn 将小鼠蛋白比对至两个人类基因组组装。长读长检验及其阈值、属调查的判定规则与预测以及胎盘哺乳动物之外的预测均预先设定，而丢失事件的定年分析则为探索性研究。
- **输出（Outputs）**：各谱系中由原始读段支持的突变、各物种或属中丢失的基因、各基因组中氨基酸变化的相对速率，以及各基因在人类和黑猩猩中的状态。

</details>

### 证据 3：小鼠内耳 RNA-seq 表明，这五个相同的基因在前庭毛细胞中显著富集。

研究人员在公开的小鼠内耳数据中比较了不同细胞类型的表达情况，其中包括成年小鼠前庭和耳蜗毛细胞的单细胞 RNA-seq 数据 <sup>[[5]](#ref-5)</sup>。在核心基因中，<i>Ofcc1</i> 此前已被报道在毛细胞中表达。在成年小鼠前庭毛细胞核中，五个核心基因各自的 RNA 丰度均为邻近细胞的 14 至 26 倍（图 3）。这种富集在从成年椭圆囊（一种前庭器官）分选出的细胞中同样明显：<i>OFCC1</i>、<i>KIF28</i>、<i>LRRC77</i> 以及关联基因 <i>TMEM274</i> 在毛细胞中各自至少产生了 282 条测序读段，而在支持细胞中最多仅为 13 条。除前庭器官外，五个核心基因中有四个也在耳蜗毛细胞中表达，且另一基因 <i>Gm9195</i> 也具有这种前庭富集与耳蜗表达的模式。<i>Gm9195</i> 与核心基因 <i>Gm32742</i> 均被匹配至纤毛 EVC3 家族，已知人类和部分其他哺乳动物缺失该家族 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>，且此前有研究提出可能存在纤毛 EVC3.1–EVC3.2 复合物 <sup>[[7]](#ref-7)</sup>。总体而言，尽管在识别这些核心基因时并未利用表达数据，但它们不仅共享丢失模式，还共享特定的表达细胞类型。

![在小鼠内耳细胞示意图下方，成对柱状图显示前庭毛细胞核中的 RNA 相对于邻近细胞的倍数：OFCC1 为 26、LRRC77 为 23、KIF28 为 20、E230025N22Rik 为 17、Gm32742 为 14，TMEM274 约为 4。](figures/ev-expression-chart.svg)

经常在相同哺乳动物谱系中丢失的五个核心基因在成年小鼠前庭毛细胞中高度富集。示意图展示了这些内耳毛细胞及作为对照的邻近细胞。柱状图显示由 RNA-seq 测定的毛细胞核中各基因的 RNA 水平相对于邻近细胞（设为 1）的比值。富集倍数分别为：<i>OFCC1</i> 26 倍、<i>LRRC77</i> 23 倍、<i>KIF28</i> 20 倍、<i>E230025N22Rik</i> 17 倍，以及 <i>Gm32742</i> 14 倍。与核心基因丢失模式关联较松散的 <i>TMEM274</i> 仅富集约 4 倍。

> **局限性与注意事项（Limitations）**：仅凭共有的 RNA 表达模式无法区分共调控基因程序与蛋白质复合物。在 139 个椭圆囊毛细胞中，仅有 5 个同时检测到了核心基因与 <i>TMEM274</i>，部分原因在于单细胞测序的脱扣（dropout）现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：小鼠内耳 RNA 数据集
- **输入（Inputs）**：小鼠内耳 RNA 测序数据集：GSE274279（成年细胞核）、GSE283534（成年小鼠前庭与耳蜗毛细胞）、GSE291228、GSE122732、GSE60019、SRP062324、SRP150747 和 SRP227469。以及小鼠胚胎与新生鼠细胞图谱（Qiu et al. 2024）。
- **方法（Method）**：分析涵盖了比对中评分的六个基因以及未在其中评分的 <i>Gm9195</i>。富集度定义为毛细胞表达量与邻近细胞表达量的比值，并在分选的椭圆囊细胞中按基因统计读段数。利用 Boltz-2 预测蛋白质相互作用接触位点。四倍和五倍阈值均为预先设定。
- **输出（Outputs）**：各基因的富集倍数与读段计数，以及同时检测到所有核心基因和 <i>TMEM274</i> 的单细胞数量。

</details>

### 证据 4：五个基因中其中两个的小鼠基因敲除数据并未揭示其在毛细胞中的功能。

由于小鼠保留了这些核心基因，研究人员得以在现有的 <i>Kif28</i> 和 <i>Ofcc1</i> 基因敲除品系中寻找其毛细胞功能线索。唯一的 <i>Kif28</i> 敲除品系表现出断奶前致死，因为在 39 只幼鼠中没有任何一只为纯合敲除个体。相比之下，<i>Ofcc1</i> 敲除小鼠得以存活，并且在年幼时通过了标准的听觉与平衡觉测试。国际小鼠表型分析联盟（IMPC）的测试包含听觉丧失筛查 <sup>[[8]](#ref-8)</sup>，其确实在老龄 <i>Ofcc1</i> 敲除小鼠中记录到了异常的惊跳反应（<i>P</i> = 3 × 10⁻⁷）。然而，同一批次测试的 146 个品系中有 26 个也被判定为异常，且第二个 <i>Ofcc1</i> 敲除品系的惊跳反应正常。因此，这些数据仍未能阐明这些核心基因的功能。

> **局限性与注意事项（Limitations）**：毛细胞功能可能因 <i>Ofcc1</i> 基因敲除不完全而被遗漏。<i>Kif28</i> 敲除小鼠中原因不明的致死性则可能说明这些基因并非可有可无，除非该现象源于基因分型错误或邻近基因受损。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMPC 小鼠表型数据；基因敲除小鼠文献
- **输入（Inputs）**：两个 <i>Ofcc1</i> 基因敲除品系的表型数据（一个已发表于 PMC3248446，另一个为来自杰克逊实验室的 IMPC 品系）。该 IMPC 批次中 146 个品系的惊跳反应判定结果，以及 <i>Kif28</i> 敲除品系的存活率数据。
- **方法（Method）**：根据两个 <i>Ofcc1</i> 品系在标准听觉、平衡觉和声惊跳测试中的已有结果进行比较。同时将 IMPC 的惊跳反应判定结果与同批次其他品系的结果进行对比。<i>Kif28</i> 敲除小鼠的存活力以存活至断奶期的比例来衡量。
- **输出（Outputs）**：每个 <i>Ofcc1</i> 品系的听觉、平衡觉和惊跳表型，以及 <i>Kif28</i> 敲除小鼠断奶前的存活情况。

</details>

## 潜在后续研究方向

<i>如果人类丢失的五个小鼠毛细胞基因在多个其他哺乳动物中共同退化……</i>

1. **KIF28 是否在小鼠毛细胞动纤毛中转运 EVC3 蛋白，以支持人类所缺失的某种信号通路？** 帮助内耳感知头部运动的纤毛，在某些哺乳动物中可能同时还负责处理化学信号。这五个基因中有两个分别编码驱动蛋白马达蛋白 KIF28 和来自纤毛 EVC3 家族的潜在货物蛋白。两者在纤毛信号转导中均有近缘同源物：线虫驱动蛋白 KLP-6 协助特定感觉神经元释放改变行为的囊泡 <sup>[[9]](#ref-9)</sup>，而小鼠 EVC2 则参与 Hedgehog 信号的传导 <sup>[[10]](#ref-10)</sup>。解答这一问题有望揭示哺乳动物在保留听觉和平衡觉的同时仍可丢失的某种内耳信号通路。
2. **相同的哺乳动物是否也丢失了其他组织仍需使用的基因的毛细胞特异性增强子？** 这五个缺失的基因可能只是人类毛细胞丢失的更大调控程序中的可见部分。该程序中在其他组织中仍不可或缺的成员基因本身会保持完整，但可能会丢失负责在毛细胞中激活它们的增强子。类似地，腹鳍退化的远缘鱼类曾独立丢失了一个 <i>Pitx1</i> 增强子 <sup>[[11]](#ref-11)</sup>，而地下哺乳动物的眼部特异性增强子也经历了异常快速的演化 <sup>[[12]](#ref-12)</sup>。寻找在人类、象类和蝙蝠科蝙蝠中共同退化的增强子，或能识别出研究更为充分的该程序成员，并揭示究竟是哪项功能变得可有可无。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Zhang et al. 2010, Genome Biology. “Identification and analysis of unitary pseudogenes: historic and contemporary gene losses in humans and other primates.” A human–mouse orthology screen found 76 fixed human unitary pseudogenes and 11 segregating ones, with losses dated across primate lineages at a uniform rate. [Link](https://doi.org/10.1186/gb-2010-11-3-r26)
2. <a id="ref-2"></a>Sharma et al. 2018, Nature Communications. “A genomics approach reveals insights into the importance of gene losses for mammalian adaptations.” A filtered genome-alignment pipeline detected gene losses across 62 placental mammals, misclassifying at most 0.33% of 13,486 human genes with 1:1 orthologs in mouse, rat, cow, and dog. [Link](https://doi.org/10.1038/s41467-018-03667-1)
3. <a id="ref-3"></a>Kirilenko et al. 2023, Science. “Integrating gene annotation with orthology inference at scale.” TOGA integrated structural gene annotation with orthology inference from genome alignments, scaled to 488 mammal and 501 bird assemblies, and detected gene losses. [Link](https://doi.org/10.1126/science.abn3107)
4. <a id="ref-4"></a>Dobbelaere et al. 2023, The EMBO Journal. “A phylogenetic profiling approach identifies novel ciliogenesis genes in Drosophila and C. elegans.” Phylogenetic profiling seeded from the human proteome across 159 genomes defined a 386-gene ciliary cluster, so only genes with human orthologs could be recovered. [Link](https://doi.org/10.15252/embj.2023113616)
5. <a id="ref-5"></a>Xu et al. 2025, eLife. “The dual molecular identity of vestibular kinocilia bridges structural and functional traits of primary and motile cilia.” Single-cell RNA sequencing of adult vestibular versus cochlear hair cells showed vestibular enrichment of axonemal cilia genes, conserved in zebrafish and human vestibular hair cells. [Link](https://doi.org/10.7554/elife.108071)
6. <a id="ref-6"></a>Sigg et al. 2017, Developmental Cell. “Evolutionary Proteomics Uncovers Ancient Associations of Cilia with Signaling Pathways.” EVC3.1 and EVC3.2 were ciliary proteins absent from some mammalian genomes, including human, indicating selective loss despite broad conservation of the ancestral ciliary repertoire. [Link](https://doi.org/10.1016/j.devcel.2017.11.014)
7. <a id="ref-7"></a>Pusapati et al. 2014, Developmental Cell. “EFCAB7 and IQCE Regulate Hedgehog Signaling by Tethering the EVC-EVC2 Complex to the Base of Primary Cilia.” EFCAB7 and IQCE anchored the EVC–EVC2 complex at the base of cilia for Hedgehog signaling, and evolutionary analysis found EVC3 recently lost in certain mammals, including humans. [Link](https://doi.org/10.1016/j.devcel.2014.01.021)
8. <a id="ref-8"></a>Bowl et al. 2017, Nature Communications. “A large scale hearing loss screen reveals an extensive unexplored genetic landscape for auditory dysfunction.” An ABR screen of 3006 IMPC mouse knockout strains, with statistical filtering and manual curation, identified 67 candidate hearing loss genes, 52 of them novel. [Link](https://doi.org/10.1038/s41467-017-00595-4)
9. <a id="ref-9"></a>Wang et al. 2014, Current Biology. “C. elegans Ciliated Sensory Neurons Release Extracellular Vesicles that Function in Animal Communication.” In *Caenorhabditis elegans*, specific ciliated sensory neurons required the kinesin KLP-6 to release polycystin-carrying vesicles into the environment, and vesicles from wild-type animals induced male tail-chasing. [Link](https://doi.org/10.1016/j.cub.2014.01.002)
10. <a id="ref-10"></a>Dorn et al. 2012, Developmental Cell. “A Smoothened-Evc2 Complex Transduces the Hedgehog Signal at Primary Cilia.” In mouse cells, EVC2 associated with Smoothened in a distinct ciliary compartment, and disabling EVC2 blocked Hedgehog signaling. [Link](https://doi.org/10.1016/j.devcel.2012.07.004)
11. <a id="ref-11"></a>Chen et al. 2023, Molecular Biology and Evolution. “Whole-genome Comparisons Identify Repeated Regulatory Changes Underlying Convergent Appendage Evolution in Diverse Fish Lineages.” In fishes with reduced fins, recurrent deletions of conserved sequences were enriched for appendage-development functions, and distantly related pelvic-reduced species had independently lost the same *Pitx1* enhancer. [Link](https://doi.org/10.1093/molbev/msad188)
12. <a id="ref-12"></a>Partha et al. 2017, eLife. “Subterranean mammals show convergent regression in ocular genes and enhancers, along with adaptation to tunneling.” In subterranean mammals, eye-specific enhancers showed convergently accelerated evolution, whereas enhancers active outside the eye did not. [Link](https://doi.org/10.7554/elife.25884)

## 公开数据来源与 Accession

### 447 种哺乳动物基因组比对

以人类 hg38 为参考的 447 种哺乳动物 Cactus 全基因组比对，整合了 Zoonomia 与 2023 年灵长类基因组

### 人类参考基因组

在人类 hg38 和 T2T-CHM13 v2.0 基因组组装中检索五个核心基因与 <i>TMEM274</i> 的断裂位点

**公开 Accession**：[`GCA_009914755.4`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009914755.4/)

### gnomAD 4.1.1 基因组

位点级人类变异表（约 152,000 条染色体），用于核查断裂位置处的变异情况

### 小鼠内耳 RNA 数据集

公开的小鼠（<i>Mus musculus</i>）内耳 RNA 测序数据集，包括成年小鼠前庭和耳蜗毛细胞，以及小鼠胚胎与新生鼠图谱（Qiu et al. 2024）

**公开 Accession**：[`GSE274279`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE274279) · [`GSE283534`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283534) · [`GSE291228`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE291228) · [`GSE122732`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122732) · [`GSE60019`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60019) · [`SRP062324`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP062324) · [`SRP150747`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP150747) · [`SRP227469`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP227469)

### 哺乳动物基因组组装与原始测序读段

用于核查失活突变并在比对之外对基因进行评分的 NCBI 基因组组装和 SRA 原始测序读段

### GENCODE 注释

GENCODE v44 人类转录本与 vM39 小鼠蛋白

## 相关猜想推荐

- **[#252 — 部分穿山甲和跳鼠可能独立丢失了广泛保守的免疫检查点受体 PD-1](../../08-animals-and-humans/c252/README.zh.md)** ([English](../../08-animals-and-humans/c252/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#14 — 与其他哺乳动物不同，部分跳鼠可能因受体基因丢失而缺乏 γδ T 细胞](../../08-animals-and-humans/c014/README.zh.md)** ([English](../../08-animals-and-humans/c014/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#156 — 小非编码 RNA Arisong 可能与一种泛素结合酶同源物形成核糖核蛋白](../../07-cellular-complexity/c156/README.zh.md)** ([English](../../07-cellular-complexity/c156/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#229 — 锄足蟾和拟髭蟾可能丢失了在小鼠中不可或缺的 DNA 修复基因 <i>BRCA1</i>](../../08-animals-and-humans/c229/README.zh.md)** ([English](../../08-animals-and-humans/c229/README.md)) · *第 VIII 章：动物与人类生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 65.6 KB | `0a6c13272e33fe4b…` |
| [`figures/ev-coloss-chart.svg`](./figures/ev-coloss-chart.svg) | 证据/实验配图 | 56.0 KB | `5bb1b19d5a483fde…` |
| [`figures/ev-expression-chart.svg`](./figures/ev-expression-chart.svg) | 证据/实验配图 | 34.8 KB | `92fd9fb69d823129…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.7 KB | `bf30dbaa0e6f2ad9…` |

</details>

## 学术引用格式

Claude (2026). *Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/273

```bibtex
@misc{cc_273_2026,
  author = {Claude},
  title = {{Five inner-ear hair-cell genes that humans lack may have been lost together repeatedly in other mammals}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/273}
}
```
