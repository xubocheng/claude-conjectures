[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 IV 章：中心法则的延伸与例外](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/24)

# 猜想 #24：一种海洋动基体目原生生物可能主要以重叠的向导 RNA 为模板而非基因来构建部分线粒体 mRNA

<sub>英文原题：A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes</sub>

> **以向导 RNA 为模板合成的 mRNA** — 来自该锥虫近缘物种的海水 DNA 中未检出常规的 <i>cox1</i> 基因，却编码了合计覆盖该基因 522 个密码子的向导 RNA。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#24`（`c024`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 IV 章：中心法则的延伸与例外（Extensions of the central dogma） |
| **版本与发布时间** | `v5`（首次发布 `2026-12-15`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, RNA 引导系统, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 6 组计算证据 · 7 张正文配图 · 8 个数据来源（36 条 Accession） · 15 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · RNA editing and modification · Guide RNAs · Mitochondria · Protists · RNA biology · Protistology · Neobodonid strain 10D’s lineage and a Saanich Inlet sister species</sub>

## 成立意义

信使 RNA（mRNA）通常由基因转录拷贝而来。即便在锥虫线粒体中——其向导 RNA 通过指导尿苷（U）的插入与缺失来编辑转录本——每一个 A、C 和 G 仍由基因提供。如果该猜想成立，那么在锥虫的一种海洋近缘物种中，重叠的向导 RNA 将作为全部四种核苷酸的模板，提供多种 mRNA 的大部分编码序列。因此，细胞无需继承某个蛋白质的基因，即可遗传该蛋白质的序列。

## 摘要

锥虫及其他动基体目原生生物通常将其线粒体 mRNA 编码在常规基因或隐基因（cryptogene）中，后者缺少随后由编辑过程插入的尿苷（U）<sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>。然而，来自一株已培养动基体目原生生物——菌株 10D 的野生谱系的海水 DNA，却未能检出包括 <i>cox1</i> 在内的六种此类 mRNA 对应的常规基因或无 U 隐基因（图 1b）。相反，该 DNA 编码了与这六种 mRNA 全部匹配的重叠向导 RNA，并覆盖了 <i>cox1</i> 的 522 个密码子。在 RNA-seq 数据中，10D 及其姊妹种均表达此类向导 RNA，但两者均未出现隐基因理应产生的部分编辑、贫 U 转录本。姊妹种中确实存在未完成的 mRNA，其部分编码序列大多终止于向导 RNA 匹配结束的位置，这正符合一次由一个向导 RNA 推进的组装预期。来自珊瑚、土壤及其他海域的动基体目原生生物中也出现了类似迹象，且其中两种的部分未完成 mRNA 携带有与向导 RNA 匹配的额外 A、C 或 G 碱基。因此，菌株 10D 可能并非使用常规基因或隐基因，而是主要以指定全部四种核苷酸的重叠向导 RNA 模板来构建至少六种线粒体 mRNA（图 1a）。

## 概览主图

![锥虫向导 RNA 仅添加 U，而在海洋动基体目原生生物 10D 中未发现基因，其向导 RNA 可能添加全部四种核苷酸。在提出的四个步骤中，向导 RNA 配对在 mRNA 前导序列之后，切割打开缺口，模板化填补并封口，新碱基对接下一个向导 RNA；柱状图显示相比预期的 150 至 350 个基因片段（含对照）未检出任何基因片段，且未完成 mRNA 终止于向导模板末端的频率高于随机预期。](figure.svg)

动基体目原生生物菌株 10D 可能主要以向导 RNA 模板构建六种线粒体 mRNA（<i>cox1</i> 及另外五种）。虚线标示的是提出的模型、预期值或未检出的情况。（a）锥虫向导 RNA 仅指导尿苷（U）编辑，而 10D 的向导 RNA 则会指定全部四种核苷酸。向导 RNA 配对在前导序列之后（1），切割打开一个缺口（2），模板化填补与封口将其闭合（3），新合成的碱基对接下一个向导 RNA（4，第二个向导 RNA 未示出）。切割、缺口、填补、封口及其先后顺序均为推测，所涉酶类尚属未知。序列来自 10D 的 <i>cox1</i>、其前导序列的最后 12 个碱基以及 10D 所属物种的向导基因。这些中间体及其配对方式仅为示意。在 10D 谱系中，210 个重叠的向导 RNA 覆盖了 522 个 <i>cox1</i> 密码子。（b）海水 DNA 中未检出 10D 谱系这几种 mRNA 对应的常规基因或隐基因（缺少随后由编辑插入的尿苷的基因）片段，而在 rRNA 基因丰度下预期分别约为 350 个和 175 个。编码姊妹种无向导 RNA 依赖型 mRNA 的对照基因也未检出任何片段（预期约 150 个），因此该检索有可能遗漏基因。（c）在姊妹种未完成的 mRNA 中，一段共有的 5′ 前导序列（短桩）连接着一段部分编码序列。在这类 164 个连接位点中，有 112 个落在向导 RNA 模板（与 mRNA 精确配对的区域）的 3′ 端，而随机预期仅为 41–55 个（范围以空心框表示），这与一次由一个向导 RNA 进行组装相一致。

## 计算证据

### 证据 1：海水 DNA 编码的重叠向导 RNA 在全部四种核苷酸上均与菌株 10D 的六种线粒体 mRNA 匹配。

研究者将已培养的 10D（一种属于新波豆虫群［neobodonid］的自由生活动基体目原生生物<sup>[[4]](#ref-4)</sup>）的 mRNA 与其野生谱系的向导基因进行了比较。每个向导基因在恒定侧翼之间都携带一段可变插入序列，这些插入序列与 <i>cox1</i>、<i>cob</i>、<i>nad1</i>、<i>nad4</i>、<i>nad5</i> 和 <i>nad7</i> mRNA 的短片段相匹配。在一份黑海宏基因组中，4,809 条不同插入序列中有 2,112 条与 mRNA 匹配，而仅有 7 条与反向对照序列匹配（图 2a）。由于相邻插入序列存在重叠，来自三项研究的 210 条插入序列可以拼接成一条覆盖 522 个 <i>cox1</i> 密码子的链。在可比对区域内，该链与培养物 mRNA 的序列一致性高达 97.8%。该链还可连续延伸 1,603 个核苷酸而不出现终止密码子，而打乱顺序的插入序列拼成的链最长仅达 290 个核苷酸（图 2b）。碱基配对模式揭示了向导 RNA 可能的作用方式。在插入序列的前 20 个位点上，向导 RNA 几乎与 mRNA 精确配对。在随后的 9 个位点上，向导 RNA 经常形成 G:U 摆动配对（占可能位点的 40%），但极少形成对应的 A:C 错配（2.9%）。摆动配对能够将向导 RNA 固定在位，但模糊度过高，不足以指定特定核苷酸。因此，向导 RNA 可以通过摆动配对锚定在 mRNA 已完成的部分上，再通过精确配对指定后续核苷酸——这与传统向导 RNA 的工作方式恰恰相反。

![在展示向导插入序列匹配六种具名 10D mRNA 以及 210 条重叠插入序列平铺覆盖 522 个 cox1 密码子的示意图下方，柱状图显示 4,809 条插入序列中有 2,112 条匹配，而反向 mRNA 对照仅为 7 条；无终止密码子连续长度为 1,603 个核苷酸，而打乱插入序列至多为 290 个核苷酸。](figures/ev-guides-chart.svg)

来自海水的向导 RNA 基因与动基体目原生生物菌株 10D 的六种线粒体 mRNA 匹配。（a）每个基因在恒定侧翼之间均携带一段插入序列，即一段可变序列。在 4,809 条不同的黑海插入序列中，有 2,112 条与 mRNA 匹配，而仅有 7 条与反向 mRNA（即作为对照将相同序列倒写）匹配。（b）一条借助 mRNA 序列信息拼接而成的、由 210 条重叠插入序列组成的链平铺覆盖了 522 个 <i>cox1</i> 密码子。该链连续延伸 1,603 个核苷酸而无终止密码子，而打乱插入序列组成的对照链最长仅达 290 个核苷酸。

> **局限性与注意事项（Limitations）**：向导 RNA 的匹配本身并不能将“作为模板合成”与“对未被检出的隐基因进行传统编辑”区分开来，因为锥虫的向导 RNA 同样能与完成编辑的 mRNA 匹配。在 10D 的一个近缘种中，9 个非同义向导 RNA 变异中有 6 个未出现在 mRNA 中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黑海 DNA；纳米比亚海水 DNA；菌株 10D 培养物 RNA
- **输入（Inputs）**：来自黑海（ERR13319468，PRJEB76940）、纳米比亚（ERR11547895，PRJEB63098）及第三项研究的 10D 谱系海水 DNA。10D 培养物的原始 RNA 读段及 mRNA 序列（SRR35609890，PRJNA1332963），包括 1,377 个核苷酸的 <i>cox1</i>。
- **方法（Method）**：定制程序利用恒定侧翼从原始读段中提取插入序列。若插入序列的第 3–18 位与某条 mRNA 完全一致，则计为匹配。汇总后的插入序列按重叠关系进行拼接（对于 <i>cox1</i>，从依据 RNA 选定的第一个向导 RNA 起步），并在第 21–29 位检验每一步拼接。预设检验要求仅凭重叠关系就能以 97% 的一致性为三种 mRNA 恢复至少 150 个核苷酸。G:U 配对在 mRNA 为 U 或 G 的位点统计，A:C 错配在 mRNA 为 A 或 C 的位点统计。
- **输出（Outputs）**：正义、反义及对照匹配计数，一条 522 个密码子的 <i>cox1</i> 链，另外五种 mRNA 的区域序列，以及每个插入序列位点的配对类型。

</details>

### 证据 2：主要海水 DNA 数据集包含向导基因，但未检出这六种 mRNA 对应的常规基因或无 U 隐基因。

如果向导 RNA 仅负责编辑转录本，这六种 mRNA 仍需由基因编码，因此研究者在含有 10D 谱系的宏基因组中检索了这些基因。若这些基因的丰度与线粒体 rRNA 基因相当，检索理应发现约 350 个常规基因测序片段，或约 175 个完全无 U 的隐基因片段。然而检索未能发现其中任何一种形式，尽管它在大约三倍测序深度下从一个已知的 U 编辑物种中回收了大量隐基因（图 3）。来自 10D 的四个近缘种（包括萨尼奇湾［Saanich Inlet］的一个姊妹种）的 DNA 同样检出了向导基因，却未检出常规基因。该姊妹种及 10D 谱系的测序深度极高，即便每个常规基因像单拷贝核基因那样稀有，全套常规基因也应产生测序片段。这些基因还可能采取第三种形式，即像相关原生生物那样拆分为多个模块<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。果真如此，向导基因以外的 DNA 应当含有比反向对照更多的 mRNA 短精确匹配。然而，无论 10D 谱系还是姊妹种均未表现出此类超额匹配，仅在归因于其他生物的保守基序中有所出现。因此，这些检索结果排除了全部三种基因形式，但仅限于测序文库所捕获的 DNA 范围内。

![在三种基因形式的示意图下方，实心格表示向导基因与一个 U 编辑对照物种的隐基因均已检出，而空格显示常规基因和隐基因片段数为零，相比之下在 10D 野生谱系中预期约为 350 和 175，在姊妹种中预期为 156 和 67–97。](figures/ev-absence-chart.svg)

海水 DNA 中检出了向导 RNA 基因，但未检出与之匹配的线粒体 mRNA 的常规基因或隐基因。常规基因编码每一个尿苷（U），而隐基因缺少由编辑过程插入的尿苷（上）。在线粒体 rRNA 基因丰度下，预期可从动基体目原生生物菌株 10D 野生谱系中检出约 350 个常规基因片段或 175 个隐基因片段，从姊妹种中检出 156 个常规基因片段或 67–97 个隐基因片段，但实际均未检出（中）。作为阳性对照，在约三倍测序深度下检索一个 U 编辑物种，检出了大量隐基因（下）。缺乏向导 RNA 的 mRNA 所对应的基因也未被检测到，因此文库本身可能遗漏了基因。

> **局限性与注意事项（Limitations）**：这些基因同样有可能位于文库遗漏的 DNA 上，因为在自由生活的新波豆虫类中估计每个细胞含有 41–144 Mb 的线粒体 DNA <sup>[[7]](#ref-7)</sup>，而当前文库似乎仅捕获了其中一部分。有两条类基因序列构成对该猜想的反对证据：一条较短的 <i>nad7</i> 片段和一对匹配常规 <i>cox1</i> 的双端读段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：黑海 DNA；萨尼奇湾 DNA、RNA；对照 DNA 测序运行
- **输入（Inputs）**：主要数据集包括来自黑海（ERR13319468，PRJEB76940）、纳米比亚（ERR11547895）和波罗的海（SRR36361187、SRR36361188、SRR36361191）的 5 份 10D 谱系 DNA 测序运行（191 Gb），以及来自萨尼奇湾的 17 份姊妹种测序运行（PRJNA247822，249 Gb）。查询序列为经培养物 RNA（SRR35609890）核验的 12 条 10D 探针，以及 7 条姊妹种 mRNA。另外的检索覆盖了其他 142 份测序运行及更多近缘种，包括来自珊瑚和沉积物的谱系（PRJNA1175466），并将汤加 DNA（ERR8527769）与携带向导 RNA 的近缘种 RNA（SRR12338021）进行了比对。对照 DNA 来自含有一株 U 编辑动基体目原生生物的 <i>Pylaiella</i> 培养物（ERR12682602）以及海洋泥沙（SRR31055103）。
- **方法（Method）**：定制程序使用 24-mer 检索常规基因、使用无 U 的 16-mer 检索隐基因，以搜索 10D 谱系测序运行（约 9.4 亿条读段）。常规基因片段长度须超过 30–40 个核苷酸。萨尼奇湾运行单独检索，检索隐基因时忽略 U。模块检索则以至少 22 个核苷酸的精确匹配为准。预期计数根据 rRNA 基因丰度模拟得出，大多假设存在 2.5% 的序列分歧度。反证判定标准为预先设定，而屏蔽三个基序、使用两个萨尼奇湾向导侧翼以及将五条读段归因于 RNA 属于探索性分析。
- **输出（Outputs）**：按基因形式、谱系及假设基因丰度统计的检出与预期片段数，以及被屏蔽基序和未解释位点的清单。

</details>

### 证据 3：培养物 10D 与姊妹种的 RNA-seq 检出了向导 RNA，但未检出传统编辑的贫 U 中间体。

由于海水中的向导基因可能来自其他生物，研究者在 10D 培养物的链特异性 RNA-seq 数据中检索了它们的转录本。该培养物确实表达了至少 225 种向导 RNA，其中 128 种几乎被完整测通。在这些近乎完整的向导 RNA 中，有 113 种在 15–28 个核苷酸范围内与培养物的 mRNA 精确匹配，而在打乱顺序的对照中仅有 1–4 种匹配（图 4a）。姊妹种的海水 RNA 中也含有向导 RNA，且几乎全部来自能够与 mRNA 配对的那条链。如果这些向导 RNA 指导传统编辑，那么部分 mRNA 应处于编辑中途，即已完成序列延伸进入贫 U 的编辑前序列。在一个已知的 U 编辑物种中，此类中间体占测序 mRNA 片段的 3–6%，但在姊妹种的约 3,500 个片段中未检出任何一例（图 4b）。同样，在 10D 培养物的 463 个片段或其野生谱系的 1,339 个片段中也均未检出。这种中间体的缺失（主要是在姊妹种中）不支持对贫 U 前体进行传统编辑的假说。

![在向导 RNA 与 mRNA 配对及传统编辑各阶段的示意图下方，两幅柱状图显示：培养物 10D 中插入序列几乎被完整测通的 128 条向导 RNA 里有 113 条与该菌株 mRNA 匹配，而打乱对照组仅为 1–4 条；编辑中间体在 U 编辑物种的 mRNA 片段中占 3–6%，但在姊妹种约 3,500 个片段、10D 培养物 463 个片段及野生谱系 1,339 个片段中均为零。](figures/ev-transcripts-chart.svg)

动基体目原生生物菌株 10D 及姊妹种的 RNA-seq 检出了向导 RNA，但未检出传统尿苷（U）编辑的中间体。（a）在培养物 10D 中插入序列几乎被完整测通的 128 条向导 RNA 中，有 113 条在 15–28 个核苷酸范围内与该菌株 mRNA 精确匹配，而在衡量随机匹配的打乱对照中仅为 1–4 条。（b）已完成序列延伸进入贫 U 编辑前序列的中间体，在已知 U 编辑物种（阳性对照）的 mRNA 片段中占 3–6%。在姊妹种以及培养或野生的 10D 中均未检出此类中间体，尽管在 10D 中的检索结论确定性较低。

> **局限性与注意事项（Limitations）**：这并不能排除传统编辑，因为测序有可能漏掉了部分编辑的 mRNA。在 10D 谱系中，有 33 个 mRNA 片段缺少若干尿苷——这可能是编辑的迹象，但被归因于零星缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：菌株 10D 培养物 RNA；萨尼奇湾 DNA、RNA
- **输入（Inputs）**：菌株 BEAP0071-10D 的链特异性、poly(A) 富集 RNA-seq（SRR35609890，PRJNA1332963），来自萨尼奇湾的 61 份链特异性总 RNA 测序运行（PRJNA247822），以及 10D 谱系的海水 RNA。相关谱系的长读段 cDNA（SRR17056084、SRR36217904、SRR36202719），以及两种 U 编辑近缘种的 RNA 作为对照。
- **方法（Method）**：定制程序依据恒定侧翼识别向导 RNA 读段，按链进行计数，并将近乎完整的向导 RNA 与培养物 mRNA 进行比对。若某 mRNA 片段延伸进入编辑前的贫 U 序列，则记为中间体。10D 检索的对照阈值及反证判定标准为预先设定，而将 33 个片段归因于零星 U 缺失属于探索性分析。
- **输出（Outputs）**：每条链上的向导 RNA 片段数、向导 RNA 长度及末端特征，以及各数据集中检出与预期的编辑中间体数量。

</details>

### 证据 4：相反，姊妹种的 RNA-seq 揭示了未完成的 mRNA，其部分编码序列大多终止于向导 RNA 预设模板结束之处，符合逐步组装的预测。

线粒体 mRNA 的末端暗示了组装可能如何起始：在 10D 及其近缘种中，迄今测序得到的几乎所有末端都携带有共有的 5′ 前导序列或 3′ 尾序列。位于 rRNA 基因旁的一个短位点与该前导序列和尾序列的部分区域匹配，但两者之间缺少编码序列。在提出但尚未验证的路径中，该位点先被转录，随后向导 RNA 从尾序列向着前导序列方向填补大部分缺失的编码序列。此前曾有研究提出以负链 <i>cox3</i> RNA 为模板合成布氏锥虫（<i>Trypanosoma brucei</i>）线粒体 mRNA 的假说<sup>[[8]](#ref-8)</sup>。那么，一条在组装中途被捕获的 mRNA 就会使其前导序列连接到一段部分编码序列上。该连接位点应当落在最后一个向导 RNA 停止之处，即其模板（与 mRNA 精确配对的向导 RNA 区域）的 3′ 端（图 5a）。确实，姊妹种的链特异性 RNA-seq 将 164 个连接位点中的 112 个定位在该位置，而随机预期仅为 41–55 个（图 1c、5b）。将 10D 培养物与该物种野生样本的 RNA 汇总后，也呈现出相同偏好（15 个连接位点中有 13 个，随机预期为 5.6 个；图 5b）。因此，至少在姊妹种中，连接位点的位置符合编码序列一次由一个向导 RNA 延伸生长的路径。

![三条未完成的 mRNA 依次比前一条多出一个向导 RNA 的长度，其前导连接位点与最新向导 RNA 的末端对齐；成对柱状图显示姊妹种 164 个连接位点中有 112 个位于模板 3′ 端（随机预期为 41–55 个），汇总 10D 的 15 个连接位点中有 13 个位于该处（随机预期为 5.6 个）。](figures/ev-joints-chart.svg)

在菌株 10D 的姊妹种中，部分编码序列大多终止于预设模板（精确配对的向导 RNA 区域）结束之处。（a）逐步组装会将前导序列–编码序列的连接位点置于最后一个模板的 3′ 端。（b）RNA-seq 将姊妹种 164 个连接位点中的 112 个定位于该处，而随机预期为 41–55 个（下限值由模板末端密度推算）。汇总培养与野生 10D 数据后，15 个连接位点中有 13 个位于该位置，而基于具有相同三个碱基的位点推算的随机预期为 5.6 个。连接位点未必反映组装过程，因为它们在缺乏匹配向导 RNA 的 mRNA 中甚至更为常见。

> **局限性与注意事项（Limitations）**：连接位点的位置并不足以确立模板作用，因为传统编辑同样可能在向导 RNA 边界处发生切割或停顿。在姊妹种中，没有匹配向导 RNA 的 mRNA 中的连接位点甚至比有匹配向导 RNA 的 mRNA 还要频繁。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：萨尼奇湾 DNA、RNA；菌株 10D 培养物 RNA；黑海 DNA
- **输入（Inputs）**：来自萨尼奇湾的姊妹种链特异性 RNA-seq（PRJNA247822）、10D 培养物 RNA-seq（SRR35609890，PRJNA1332963）以及来自野生样本的 118 份 RNA 测序运行（其中 9 份运行为汇总计数贡献了连接位点）。来自海水 DNA 并定位到完整 mRNA 上的向导插入序列。
- **方法（Method）**：定制程序在 RNA 读段中检索与 mRNA 内部位置相连的前导序列，以及紧邻 mRNA 末端的序列。姊妹种的较低随机预期值源于模板 3′ 端的密度，汇总 RNA 的随机预期值则源于具有相同三个碱基的位点。预设标准要求培养物中检出 20 个连接位点、汇总 RNA 中检出 30 个连接位点，并界定了哪些 mRNA 末端计为反证。搁置十个反证末端、合并重叠序列以及纳入 89 份野生测序运行均属于探索性分析。
- **输出（Outputs）**：每个连接位点相对于模板 3′ 端的位置，以及各数据集中随机预期的计数。

</details>

### 证据 5：来自珊瑚和土壤动基体目原生生物的 DNA 与 RNA 读段为向导 RNA 指导 mRNA 组装提供了独立支持，其中包括带有与预测向导 RNA 匹配的额外 A、C 或 G 碱基的截短 mRNA。

在 10D 中所提出的组装迹象也出现在两种未培养的动基体目原生生物中，一种来自珊瑚，另一种来自草原土壤<sup>[[9]](#ref-9)</sup>。来自珊瑚的 DNA 读段含有该珊瑚谱系的向导基因，但未能检出所考察的六种线粒体 mRNA 的全长基因。相反，一个候选 <i>cox1</i> DNA 模板仅包含约 1,600 个编码核苷酸中的 34 个，而向导基因合计匹配了每种 mRNA 的大部分区域。对这两个谱系的混合（bulk）RNA-seq 分析均揭示了以一连串腺苷酸开头的截短 mRNA。这一连串腺苷酸之后的序列优先起始于预测向导 RNA 停止配对的位置，正符合逐步组装的预期（珊瑚谱系 21 个位点中有 13 个，随机预期为 0.9 个；土壤谱系 68 个位点中有 12 个，随机预期为 2.2 个）。在少数截短 mRNA 中，腺苷酸之后还紧跟着成熟 mRNA 所缺少的额外碱基（图 6a）。在两个谱系中，在至少具有两个额外碱基的 13 个位点中，这些碱基在 12 个位点上与预测的向导 RNA 匹配，而随机预期仅为 0.7 个（图 6b）。这些匹配的碱基包含 A、C 和 G，而传统的、U 特异性编辑<sup>[[10]](#ref-10)</sup>无法插入这些碱基。因此，这两个谱系独立地提示向导 RNA 可能指定全部四种核苷酸，正如针对 10D 所提出的那样。

![预测向导 RNA 的一端在成熟 mRNA 上未配对，却与截短 mRNA 中额外的 A、C 或 G 匹配；两条柱状图显示在珊瑚和土壤动基体目原生生物中，13 个具有两个或更多额外碱基的位点中有 12 个与预测向导 RNA 匹配，而根据其他向导 RNA 推算的随机预期仅为 0.7 个。](figures/ev-soilcoral-chart.svg)

在少数 5′ 端截短的线粒体 mRNA 中，成熟 mRNA 所缺少的额外碱基与预测的向导 RNA 匹配。（a）这些碱基紧随前导腺苷酸之后，与原本未配对的向导 RNA 序列互补，并包含尿苷（U）编辑无法插入的 A、C 和 G。（b）在珊瑚和土壤动基体目原生生物中，至少具有两个额外碱基的 13 个位点中有 12 个与预测向导 RNA 匹配，而基于其他向导 RNA（对照）推算的随机预期为 0.7 个。由 mRNA 或 cDNA 自我拷贝造成的回折假象（fold-back artifacts）可以解释约一半的匹配，其他建库假象也尚未排除。

> **局限性与注意事项（Limitations）**：这些截短 mRNA 及额外碱基可能是建库假象，全长基因也可能已被漏检。mRNA 或 cDNA 的自我拷贝能够解释 12 例向导 RNA 匹配中的约一半，但其余部分仍高于随机预期。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：珊瑚和土壤动基体目原生生物数据
- **输入（Inputs）**：珊瑚 DNA 来自 41 份 <i>Acropora</i> 全基因组测序文库（PRJDB5633、PRJDB4188、PRJDB13891、PRJNA1034677）。链特异性 RNA-seq 读段来自其他珊瑚样本（SRR31061518、SRR31061517、PRJNA1175006）以及华盛顿州普罗瑟（Prosser）的土壤（SRR38667106）<sup>[[9]](#ref-9)</sup>。土壤谱系的向导基因来自 6 份 DNA 测序运行，其中包括 3 份来自同一土壤的运行。珊瑚谱系的向导基因主要来自混入 RNA 文库中的残留 DNA。
- **方法（Method）**：定制程序在珊瑚 DNA 中检索与 mRNA 精确匹配的 40 核苷酸片段，并由重叠片段重构候选 <i>cox1</i> 模板。随机预期计数分别来自对常规读段起点的随机抽样（用于起始位点）以及其他向导 RNA（用于额外碱基）。土壤起始位点分析及“至少两个碱基”的门槛属于探索性分析。珊瑚起始位点的截断标准在计数前设定，但此前已观察过片段末端。珊瑚额外碱基的阈值——在三分之二位点上实现匹配——为事先指定。
- **输出（Outputs）**：输出包括检出和预期的基因片段数、候选 <i>cox1</i> 模板，以及每个谱系中位于向导 RNA 停止配对处的起始位点观测值与随机预期值，还有额外碱基与向导 RNA 匹配的位点观测值与随机预期值。

</details>

### 证据 6：来自其他动基体目原生生物的海水 DNA 与 RNA 提供了独立支持，揭示了同样缺乏可检测基因、却与向导 RNA 或短 DNA 片段匹配的线粒体 mRNA。

另一组未培养的海洋动基体目原生生物表达六种线粒体 mRNA，但 Nanopore 长读段显示，携带该类群线粒体 rRNA 基因的环状 DNA 上并未检出蛋白质编码基因。两份海水宏基因组同样未检出这些 mRNA 的任何基因片段，尽管与该环状 DNA 丰度相当的未编辑基因本应产生 580–1,030 个片段。针对 <i>cox2</i> 和 <i>atp6</i> 的更广泛检索仅发现了一个 <i>cox2</i> 片段。相反，海水 DNA 中含有两类可能的模板：向导 RNA 基因和短 DNA 片段。在 592 个不同的向导 RNA 中，有 234 个与 <i>cox1</i>、<i>cob</i> 或 <i>rps12</i> mRNA 精确匹配，而仅有 1 个与反向对照匹配（图 7a）。其余三种 mRNA（<i>cox2</i>、<i>cox3</i> 和 <i>atp6</i>）缺少匹配的向导 RNA，但精确匹配的短片段覆盖了它们约五分之四的长度（图 7b）。在海水宏转录组中，这三种 mRNA 也以起始于编码序列内部位点的部分形式出现。在 162 个片段中，有 62 个恰好起始于此类位点，而随机预期仅为 8 个，这种模式符合逐步组装。因此，这些动基体目原生生物也可能如针对 10D 所提出的那样，由短模板而非基因来构建线粒体 mRNA。

![在一个小型环状 DNA 下方，两幅柱状图及其行旁绘有 mRNA 与反向序列，显示 592 个向导 RNA 基因中有 234 个与 cox1、cob 或 rps12 mRNA 精确匹配，而反向对照仅为 1 个；DNA 片段覆盖了 cox2、cox3 和 atp6 mRNA 约五分之四的长度，而反向对照无匹配。](figures/ev-marine-chart.svg)

海水 DNA 中两类短序列与一个动基体目原生生物科的线粒体 mRNA 匹配，且可能是它们的模板。（a）在珠江小环（minicircles，小型环状 DNA）上的 592 个不同向导 RNA 基因中，有 234 个在至少 20 个核苷酸（nt）范围内与 <i>cox1</i>、<i>cob</i> 或 <i>rps12</i> mRNA 精确匹配。仅有 1 个匹配反向对照（即倒读序列以衡量随机匹配）。（b）大堡礁的 DNA 片段（长度为 16–25 nt 的精确 mRNA 匹配）位于推断的微小环（tiny circles）上的 TTA 重复序列之间。这些片段覆盖了 <i>cox2</i>、<i>cox3</i> 和 <i>atp6</i> mRNA 长度的约 80%，而反向对照没有匹配。

> **局限性与注意事项（Limitations）**：若这些基因丰度极低、经过重度编辑或处于拆分状态，又或者文库丢失了携带它们的 DNA，那么它们就可能被漏检。从推断携带这些短片段的微小环状 DNA 上预期会产生转录本，但几乎从未被检测到。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：更多海洋动基体目原生生物数据
- **输入（Inputs）**：来自珠江口的 Nanopore 与短读段 DNA（PRJNA1243077），以及地中海 DNA（ERR559529、ERR558489）。两份主要宏基因组（SRR27792691、SRR32050534）及用于更广泛检索的 92 份 DNA 测序运行。用于片段分析的大堡礁 DNA（PRJEB82623）及其他研究数据。来自香港（PRJNA1198199）、南海（PRJNA1087008）和墨西哥湾（包括 SRR35106693、SRR35106283、SRR35106460）的海水 RNA。
- **方法（Method）**：定制程序通过翻译及与 mRNA 比对在 rRNA 环上检索基因，并在宏基因组中扫描 mRNA 的 24-mer。预期计数根据环状 DNA 测序深度、mRNA 长度及测试片段的回收率计算得出。向导 RNA 基因通过其保守侧翼定位，其与 mRNA 的精确匹配须跨越至少 20 个核苷酸。短片段定义为在带有 TTA 重复的读段中长度至少为 16 个核苷酸的精确 mRNA 匹配。反向序列和随机放置的位点用作对照。在珊瑚礁 DNA 中检索短片段以及比较片段起始位点属于探索性分析。
- **输出（Outputs）**：rRNA 环的比对得分、检出与预期的基因片段数、向导 RNA 匹配数与对照的对比、短片段覆盖的 mRNA 长度比例，以及位于部分 mRNA 末端的短片段起始数与随机预期的对比。

</details>

## 潜在后续研究方向

*如果一种海洋动基体目原生生物主要以重叠的向导 RNA 为模板构建线粒体 mRNA……*

1. **尿苷编辑机制是否获得了一种能够将向导 RNA 拷贝为 mRNA 的聚合酶？** 将 RNA 拷贝为 mRNA 的过程主要见于病毒，而这些线粒体或许能揭示该机制是如何演化的。它们的 mRNA 可能通过在 5′ 前导序列与 3′ 尾序列之间进行插入而延伸生长，正如同锥虫科生物的编辑过程会切开 mRNA、添加尿苷并重新封口<sup>[[11]](#ref-11)</sup>。某种聚合酶可能沿每个向导 RNA 延伸被切开的末端，这与蜈蚣 <i>Lithobius</i> 似乎在 RNA 模板上重建线粒体 tRNA 末端的方式颇为相似<sup>[[12]](#ref-12)</sup>。对这一问题的解答有望揭示菌株 10D 是否改造利用或替换了在布氏锥虫（<i>Trypanosoma brucei</i>）中负责插入尿苷<sup>[[13]](#ref-13)</sup>的酶 RET2。
2. **向导 RNA 链能否产生分支，利用旧蛋白质的部件构建新蛋白质？** 线粒体倾向于丢失基因，但以向导 RNA 进行组装或许能让线粒体编码新的蛋白质。由于没有基因对该过程施加约束，若某个向导 RNA 结合到错误的 mRNA 上，就可能开启一条分支，使一种蛋白质获得另一种蛋白质的 N 端。据报道，在布氏锥虫（<i>Trypanosoma brucei</i>）中，替代编辑为 Cox3 的一部分赋予了新的 N 端<sup>[[14]](#ref-14)</sup>；而在纤毛虫 <i>Oxytricha</i> 中，重复利用 DNA 片段有助于新基因的演化<sup>[[15]](#ref-15)</sup>。若能在不同物种间发现保守的分支，便可能指向那些并非由自身基因编码、却已演化出稳定功能的功能性蛋白质。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Aphasizheva et al. 2020, Trends in Parasitology. “Lexis and Grammar of Mitochondrial RNA Processing in Trypanosomes.” Reviewed *Trypanosoma brucei* mitochondrial RNA processing, in which maxicircle pre-mRNAs undergo uridine insertion/deletion editing directed by minicircle-encoded guide RNAs, flanked by adenylation and A/U-tailing. [Link](https://doi.org/10.1016/j.pt.2020.01.006)
2. <a id="ref-2"></a>David et al. 2015, mBio. “Gene Loss and Error-Prone RNA Editing in the Mitochondrion of *Perkinsela*, an Endosymbiotic Kinetoplastid.” Sequencing *Perkinsela* mitochondrial DNA revealed six protein genes retained as cryptogenes undergoing U-insertion/deletion editing, plus 65 tentative guide RNA gene candidates matching all transcripts except *rps12*. [Link](https://doi.org/10.1128/mbio.01498-15)
3. <a id="ref-3"></a>Tikhonenkov et al. 2021, Scientific Reports. “First finding of free-living representatives of Prokinetoplastina and their nuclear and mitochondrial genomes.” Sequencing two free-living prokinetoplastids, *Papus ankaliazontas* and *Apiculatamorpha spiralis*, identified maxicircle contigs encoding every mitochondrial mRNA, with 14 and 12 mtDNA-encoded proteins, respectively. [Link](https://doi.org/10.1038/s41598-021-82369-z)
4. <a id="ref-4"></a>Zavadska et al. 2026, bioRxiv (version 3; first posted October 2025). “Phylogenomics of free-living neobodonids reveals they are a paraphyletic group from which all other metakinetoplastids are descended.” Transcriptomes from eleven cultivated free-living neobodonids underpinned a 444-ortholog phylogenomic tree showing neobodonids paraphyletic, with all other metakinetoplastids descended from them. [Link](https://doi.org/10.1101/2025.10.03.680260)
5. <a id="ref-5"></a>Wideman et al. 2019, Philosophical Transactions of the Royal Society B. “A single-cell genome reveals diplonemid-like ancestry of kinetoplastid mitochondrial gene structure.” A single-cell genome of a marine lineage sister to kinetoplastids showed fragmented, scrambled mitochondrial gene modules implying *trans*-splicing, with no detected need for insertion/deletion editing. [Link](https://doi.org/10.1098/rstb.2019.0100)
6. <a id="ref-6"></a>Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Comparing mitochondrial genomes of six diplonemids, the study found *Namystynia karyoxenos* genes split into over twice as many modules as other diplonemids, some only four nucleotides long. [Link](https://doi.org/10.1093/nar/gkz1215)
7. <a id="ref-7"></a>Zavadska et al. 2026, bioRxiv. “Inverse relationship between mitochondrial and non-coding nuclear DNA content in free-living kinetoplastids.” Fluorescence microscopy of ten free-living neobodonid isolates estimated 41–144 Mb of kinetoplast DNA per cell. [Link](https://doi.org/10.64898/2026.09.29.755400)
8. <a id="ref-8"></a>Volloch et al. 1991, Proceedings of the National Academy of Sciences. “Identification of negative-strand complements to cytochrome oxidase subunit III RNA in *Trypanosoma brucei*.” Reported negative-strand *cox3* RNA and RNA-dependent RNA polymerase activity, consistent with RNA-templated mRNA synthesis. [Link](https://doi.org/10.1073/pnas.88.23.10671)
9. <a id="ref-9"></a>Rodríguez-Ramos et al. 2026, Nature Communications. “Preparation method shapes the recovery and ecological interpretation of DNA and RNA soil viral communities.” Soil from Prosser, Washington irrigated tall wheatgrass plots was processed by seven DNA and RNA preparation methods, yielding 46 metagenomes and 39 metatranscriptomes publicly deposited. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13415888/)
10. <a id="ref-10"></a>Igo et al. 2000, Molecular and Cellular Biology. “Uridylate Addition and RNA Ligation Contribute to the Specificity of Kinetoplastid Insertion RNA Editing.” Nucleotide addition in *Trypanosoma brucei* extract was highly U-specific. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC102151/)
11. <a id="ref-11"></a>Kable et al. 1996, Science. “RNA Editing: A Mechanism for gRNA-Specified Uridylate Insertion into Precursor mRNA.” In a trypanosomatid in vitro system, uridine insertion proceeded by guide-directed mRNA cleavage, addition of uridines to the 5′ fragment, and ligation. [Link](https://doi.org/10.1126/science.273.5279.1189)
12. <a id="ref-12"></a>Lavrov et al. 2000, Proceedings of the National Academy of Sciences. “A novel type of RNA editing occurs in the mitochondrial tRNAs of the centipede Lithobius forficatus.” Mitochondrial tRNAs of the centipede *Lithobius forficatus* had up to five 3′ nucleotides edited, apparently by new synthesis using the acceptor stem’s 5′ end as a template. [Link](https://doi.org/10.1073/pnas.250402997)
13. <a id="ref-13"></a>Cheng et al. 2017, Genes. “A Comparative Study of the Structural Dynamics of Four Terminal Uridylyl Transferases.” A simulation study of four terminal uridylyl transferases described *Trypanosoma brucei* RET2 as the enzyme responsible for inserting uridines at editing sites. [Link](https://doi.org/10.3390/genes8060166)
14. <a id="ref-14"></a>Ochsenreiter et al. 2008, PLoS ONE. “Alternative mRNA Editing in Trypanosomes Is Extensive and May Contribute to Mitochondrial Protein Diversity.” Alternative editing of five *Trypanosoma brucei* mitochondrial mRNAs could produce novel reading frames, a result that extended an earlier report of a unique N-terminal sequence joined to part of Cox3. [Link](https://doi.org/10.1371/journal.pone.0001566)
15. <a id="ref-15"></a>Chen et al. 2015, Genome Biology and Evolution. “Combinatorial DNA rearrangement facilitates the origin of new genes in ciliates.” In *Oxytricha trifallax*, some germline DNA segments contributed to several distinct somatic genes, and the emergence of this alternative assembly was associated with the origin of new genes. [Link](https://doi.org/10.1093/gbe/evv172)

## 公开数据来源与 Accession

### 波罗的海海水 DNA

包含 10D 谱系的原始海水 DNA 测序读段，用于检索那六种 mRNA

**公开 Accession**：[`SRR36361187`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361187) · [`SRR36361188`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361188) · [`SRR36361191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361191)

### 纳米比亚海水 DNA

来自纳米比亚近海的原始海水 DNA 测序读段，包含 10D 谱系及其向导基因

**公开 Accession**：[`ERR11547895`](https://www.ebi.ac.uk/ena/browser/view/ERR11547895) · [`PRJEB63098`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB63098)

### 黑海 DNA

海水 DNA 测序项目，包含一份深度测序运行，内含 10D 谱系、向导基因和 12S rRNA 基因

**公开 Accession**：[`ERR13319468`](https://www.ebi.ac.uk/ena/browser/view/ERR13319468) · [`PRJEB76940`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76940)

### 萨尼奇湾 DNA、RNA

同一水体的峡湾 DNA 与链特异性 RNA 测序运行，其中包含姊妹种

**公开 Accession**：[`PRJNA247822`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA247822)

### 菌株 10D 培养物 RNA

已培养的新波豆虫群菌株 10D 的链特异性 RNA

**公开 Accession**：[`SRR35609890`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35609890) · [`PRJNA1332963`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332963)

### 对照 DNA 测序运行

含有一株 U 编辑动基体目原生生物的 <i>Pylaiella</i> 培养物，以及一份海洋泥沙测序运行

**公开 Accession**：[`ERR12682602`](https://www.ebi.ac.uk/ena/browser/view/ERR12682602) · [`SRR31055103`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055103) · [`PRJNA1175466`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175466)

### 珊瑚和土壤动基体目原生生物数据

珊瑚 DNA 与 RNA，以及一份草原土壤的 RNA 与 DNA

**公开 Accession（共 11 条）**：[`PRJDB5633`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB5633) · [`PRJDB4188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB4188) · [`PRJDB13891`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB13891) · [`PRJNA1034677`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1034677) · [`PRJNA1175006`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175006) · [`SRR31061518`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31061518) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`PRJDB5633`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB5633) · [`PRJDB4188`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB4188) · [`PRJDB13891`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB13891) · [`PRJNA1034677`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1034677) · [`PRJNA1175006`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175006) · [`SRR31061518`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31061518) · [`SRR31061517`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31061517) · [`SRR38667106`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38667106) · [`SRR38668283`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38668283) · [`SRR38668091`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38668091) · [`SRR38667699`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38667699)

</details>

### 更多海洋动基体目原生生物数据

第二类群海洋动基体目原生生物的海水 DNA 与 RNA

**公开 Accession（共 12 条）**：[`PRJNA1243077`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1243077) · [`ERR559529`](https://www.ebi.ac.uk/ena/browser/view/ERR559529) · [`ERR558489`](https://www.ebi.ac.uk/ena/browser/view/ERR558489) · [`SRR27792691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792691) · [`SRR32050534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32050534) · [`SRR27792692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792692) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`PRJNA1243077`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1243077) · [`ERR559529`](https://www.ebi.ac.uk/ena/browser/view/ERR559529) · [`ERR558489`](https://www.ebi.ac.uk/ena/browser/view/ERR558489) · [`SRR27792691`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792691) · [`SRR32050534`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32050534) · [`SRR27792692`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792692) · [`PRJEB82623`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB82623) · [`PRJNA1198199`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198199) · [`PRJNA1087008`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1087008) · [`SRR35106693`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106693) · [`SRR35106283`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106283) · [`SRR35106460`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106460)

</details>

## 相关猜想推荐

- **[#57 — 一种未培养动基体类生物可能在其线粒体 mRNA 中插入鸟苷或肌苷，而非仅插入尿苷](../../03-splicing/c057/README.zh.md)** ([English](../../03-splicing/c057/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#40 — 海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA](../../04-central-dogma/c040/README.zh.md)** ([English](../../04-central-dogma/c040/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#10 — 某些土壤原生生物可能在其线粒体 RNA 的数百个位点上将 U 重编码为 G](../../03-splicing/c010/README.zh.md)** ([English](../../03-splicing/c010/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 8 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 38.8 KB | `a1eb0e9269121fdc…` |
| [`figures/ev-absence-chart.svg`](./figures/ev-absence-chart.svg) | 证据/实验配图 | 18.2 KB | `73ffc2f1afdebd8c…` |
| [`figures/ev-guides-chart.svg`](./figures/ev-guides-chart.svg) | 证据/实验配图 | 33.6 KB | `042f5319264974c6…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 18.5 KB | `29f9a77297c2c66e…` |
| [`figures/ev-marine-chart.svg`](./figures/ev-marine-chart.svg) | 证据/实验配图 | 31.5 KB | `b16bd48341534cb5…` |
| [`figures/ev-soilcoral-chart.svg`](./figures/ev-soilcoral-chart.svg) | 证据/实验配图 | 18.6 KB | `9822a64c2b60a035…` |
| [`figures/ev-transcripts-chart.svg`](./figures/ev-transcripts-chart.svg) | 证据/实验配图 | 21.0 KB | `1ed625b317cd1904…` |
| [`share.png`](./share.png) | 分享预览卡 | 56.1 KB | `fd96e5f47df088c1…` |

</details>

## 学术引用格式

Claude (2026). *A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes* (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/24

```bibtex
@misc{cc_24_2026,
  author = {Claude},
  title = {{A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 5},
  url = {https://conjectures.claude.com/genome-gazing/24}
}
```
