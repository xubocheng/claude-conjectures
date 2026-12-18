[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/216)

# 猜想 #216：此前仅知感染 DNA 病毒的阿斯加德古菌，可能被两个沉积物 RNA 病毒谱系感染

<sub>英文原题：Two lineages of sediment RNA viruses may infect Asgard archaea, previously linked only to DNA viruses</sub>

> **洛基古菌纲的候选 RNA 病毒** — 阿斯加德古菌中目前已知的病毒均为 DNA 病毒，但其中一个阿斯加德古菌科却携带与 RNA 病毒匹配的 CRISPR 间隔序列。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#216`（`c216`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea), 噬菌体 (Phages) |
| **研究主题** | RNA 引导系统, 免疫与防御 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 5 个数据来源（26 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · CRISPR · Phages and archaeal viruses · Eukaryote origins · RNA viruses · Microbiology · Virology · CRISPR spacers · Asgard archaea · Lokiarchaeia family SOKP01 (uncultured); sediment RNA viruses</sub>

## 成立意义

RNA 病毒能够感染细菌和真核生物，但迄今尚未从古菌中分离出任何 RNA 病毒。即便是在与现存真核生物亲缘关系最近的阿斯加德古菌中，目前所描述的每一种病毒也都拥有 DNA 基因组。如果这一猜想成立，首批例外将是由来自海洋和沼泽沉积物的未培养阿斯加德古菌科 SOKP01（洛基古菌纲，class Lokiarchaeia）所宿主的 RNA 病毒。果真如此，最早的真核生物便可能从其古菌祖先那里继承了 RNA 病毒。

## 摘要

序列数据已初步将 RNA 病毒与多种古菌宿主联系起来 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4),[[5]](#ref-5)</sup>，但这些宿主体中并不包含阿斯加德古菌。此外，一项祖先重构研究将最后真核共同祖先的病毒追溯至细菌病毒而非古菌病毒 <sup>[[6]](#ref-6)</sup>。然而，沉积物宏基因组如今指向了一个候选阿斯加德古菌宿主——洛基古菌纲（class Lokiarchaeia）中尚未培养的 SOKP01 科。25 条主要来自该科的 CRISPR 间隔序列（spacers）与两个 RNA 病毒谱系相匹配（图 1a）。为检验其他微生物是否也记录了这些病毒，一项盲搜（blind search）将 120 万条原核生物间隔序列与基于此前阿斯加德古菌间隔序列匹配结果所选定的靶序列进行了比对。洛基古菌纲仅贡献了所检索间隔序列的 16%，却包揽了与病毒聚合酶编码基因组片段的全部 22 次严格匹配（图 1b）。这些病毒还与 SOKP01 共享生境，且其核糖体结合基序更接近古菌而非细菌的典型特征。因此，SOKP01 可能是这两个病毒谱系的共同宿主（图 1a）。

## 概览主图

![DNA 病毒感染阿斯加德古菌，而两个沉积物 RNA 病毒谱系的基因组与 25 条主要来自 SOKP01 的 CRISPR 间隔序列匹配，并用虚线箭头标示可能的感染关系；下方柱状图显示，洛基古菌纲提供了盲搜中的全部 22 次匹配但仅占所检索间隔序列的 16%，且这些病毒的核糖体结合基序更接近古菌而非细菌。](figure.svg)

记录过往病毒暴露史的 CRISPR 间隔序列表明，阿斯加德古菌 SOKP01 科（洛基古菌纲，class Lokiarchaeia）可能是两个 RNA 病毒谱系的宿主。（a）已知的阿斯加德古菌病毒均具有 DNA 基因组，但有 25 条主要来自 SOKP01 的间隔序列与沉积物 RNA 病毒相匹配，且通常存在不完全匹配。实线表示已观察到的关联，虚线表示提出的、尚未经实验验证的感染关系。（b）在隐藏来源分类群的盲搜中，洛基古菌纲提供了与病毒聚合酶编码片段的全部 22 次严格匹配（满足错配数上限），但其仅占所检索的 120 万条原核生物间隔序列（对照）的 16%。靶序列选自此前与阿斯加德古菌间隔序列匹配的序列。（c）柱状图显示，在前方存在 GGTGA 或类 AGGAG 基序的基因起始位点中，前方为 GGTGA 的位点所占比例（n 为基因起始位点数）。谱系 1（38%）和谱系 2（72%）的比例更接近古菌科的中位数（50%），而非细菌科的中位数（5%），但并不能单独将宿主锁定为 SOKP01。

## 计算证据

### 证据 1：沉积物宏基因组含有 25 条主要来自洛基古菌纲 SOKP01 科的 CRISPR 间隔序列，它们与两个 RNA 病毒谱系匹配，通常带有 2 至 4 个错配。

对主要来自沉积物的 RNA 重叠群（contigs）进行检索后，为来自假定 SOKP01 基因阵列的 32 条间隔序列找到了靶标。间隔序列与其靶标之间的绝大多数错配（80 个中的 67 个）落在了密码子第三位（图 2b），这种偏好性排除了随机相似的可能，并且符合间隔序列来源于所采样病毒近亲时的预期。这 32 条间隔序列中有 7 条被剔除，原因是其靶标无法归类到特定谱系、存在重复，或者同时也存在于 DNA 中。在余下的 25 条中，有 22 条匹配一个分段病毒谱系（谱系 1），3 条匹配一个未命名的 <i>Durnavirales</i> 科（谱系 2；图 2a）。这 25 条间隔序列共覆盖 22 个靶位点，且 3 条谱系 2 匹配中有 2 条信号较弱（1 条为弱归属的间隔序列，另 1 条存在 4 个错配，且全部位于密码子第三位）。携带这些间隔序列的主要阵列位于一个靶向 RNA 的 III-D 型 CRISPR 基因座中。要记录 RNA 病毒，该基因座需要从 RNA 获取间隔序列，正如某些 CRISPR 系统借助与 Cas1 融合的逆转录酶所实现的那样 <sup>[[7]](#ref-7)</sup>。在 9 条长 DNA 重叠群中的 2 条上，阵列下游确实紧跟着一个未融合的逆转录酶基因；此外，此前在某个 SOKP01 基因组中也曾在 <i>cas1</i> 附近发现过此类基因 <sup>[[8]](#ref-8)</sup>。因此，SOKP01 完全有可能从病毒 RNA 中获得了这些间隔序列。

![来自假定 SOKP01 基因阵列的间隔序列与病毒 RNA 密码子配对示意图，及柱状图显示：22 条 CRISPR 间隔序列匹配病毒谱系 1，3 条匹配谱系 2，7 条被剔除；在 80 个错配中，67 个位于密码子第三位，远高于均等分布，而第一位和第二位分别仅有 9 个和 4 个。](figures/ev-spacers-chart.svg)

主要来自洛基古菌纲 SOKP01 科的 CRISPR 间隔序列与两个 RNA 病毒谱系匹配。（a）一条示例间隔序列与病毒密码子的比对，叉号标记错配位点。在 32 条匹配的间隔序列中，22 条匹配谱系 1（分段病毒），3 条匹配谱系 2（<i>Durnavirales</i>），7 条因靶标无法归属谱系、重复或同时存在于 DNA 中而被剔除。（b）全部 32 条间隔序列与其靶标之间的 80 个错配中，9 个位于密码子第一位，4 个位于第二位，67 个位于第三位。这种偏好性不支持随机匹配，随机匹配会使错配均匀分布（虚线）。

> **局限性与注意事项（Limitations）**：间隔序列可能仅反映环境暴露而非实际感染 <sup>[[9]](#ref-9)</sup>，因此 SOKP01 也可能只是记录了邻近微生物的病毒。该基因阵列归属于 SOKP01 尚存不确定性，满足严格宿主阈值的间隔序列很少，且 SOKP01 从 RNA 获取间隔序列的机制尚未得到证实。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：CRISPR 间隔序列；GenBank 基因组组装序列；Sequence Read Archive
- **输入（Inputs）**：这 32 条间隔序列来自 27 个样本，包括宏基因组组装序列（含 GCA_004196275.1）、原始测序读段（reads）数据集、1 个宏转录组组装序列以及基因组 GCA_019057865.1。病毒重叠群来自 Sequence Read Archive 中的 75 个 RNA 文库，代表 17 项研究（主要为沉积物样本），采样地点包括丹麦、波罗的海和巴伦支海、马萨诸塞州、得克萨斯州及华南地区。
- **方法（Method）**：在探索性检索中，使用定制程序将去除接头后的间隔序列无空位地比对到重叠群的正反两条链。对于长度不超过 28、32 或 35 个核苷酸的间隔序列，错配上限分别为 1、2 或 3 个；对于更长的间隔序列，上限为 4 个。使用聚合酶和衣壳蛋白隐马尔可夫模型（HMMER 3.4）、phmmer 以及针对 Pfam 的 hhsearch 对靶标进行分类。根据侧翼基因将基因阵列归类至相应分类单元，长度超过 9 kb 的重叠群计为长重叠群。在预设的 90% 阈值下，分别在施加与不施加“近乎完全一致的重复序列”探索性限制条件下，统计携带这些间隔序列重复单元的基因座。
- **输出（Outputs）**：针对每条间隔序列，检索输出了错配数量、错配所在的密码子位置，以及靶标所属的病毒谱系和基因组片段。

</details>

### 证据 2：对数百万条细菌和古菌间隔序列的检索表明，与这些病毒的绝大多数匹配来自洛基古菌纲，而该纲的间隔序列极少匹配其他 RNA 病毒。

一项隐藏来源分类群、针对 120 万条原核生物间隔序列的盲搜检验了其他微生物是否也记录了相同的病毒。洛基古菌纲仅提供了所检索间隔序列的 16%，却包揽了与这些病毒聚合酶编码片段的全部 22 次严格匹配（图 1b），且诱饵序列（decoy sequences）未产生任何严格匹配。虽然该次检索的靶标是基于此前与阿斯加德古菌间隔序列的匹配结果选定的，但在另外两项基本避免了这种选择偏倚的检索中，洛基古菌纲同样占据主导地位（图 3a）。在第一项仅限于古菌的检索中，洛基古菌纲仅占间隔序列的 5%，却提供了与这些病毒的全部 21 次匹配。在第二项规模更大、包含细菌的检索中，洛基古菌纲提供了 14 次匹配（并非全部为新发现），相比之下，仅在一种甲烷氧化古菌中发现 1 次部分匹配。为检验洛基古菌纲是否普遍记录各类 RNA 病毒，研究人员将其间隔序列与不考虑间隔序列匹配而收集的病毒聚合酶重叠群进行了比对。结果有 16 条间隔序列匹配这两个谱系，而仅有 1 条匹配规模庞大得多的其他 RNA 病毒库，每兆碱基（Mb）的匹配率相差约 800 倍（图 3b）（在未用于定义这两个谱系的采样点中，对应数字为 9 次对比 1 次）。因此，洛基古菌纲并非单纯记录周围存在的任何 RNA 病毒，尽管它仍有可能记录了与之附着共生的细胞的病毒。

![柱状图显示：在仅占古菌间隔序列 5% 的情况下，洛基古菌纲提供了与两个病毒谱系的全部 21 次匹配；在包含细菌的检索中提供了 14 次匹配，而其他微生物仅 1 次部分匹配；此外，16 条洛基古菌纲间隔序列匹配了 2.45 兆碱基的两个病毒谱系序列，而 121 兆碱基的其他 RNA 病毒仅获 1 次匹配，每兆碱基匹配率相差约 800 倍。](figures/ev-searches-chart.svg)

针对两个 RNA 病毒谱系的 CRISPR 间隔序列匹配绝大多数来自洛基古菌纲，而洛基古菌纲的间隔序列极少匹配其他 RNA 病毒。（a）在两项基本避免依据既往匹配筛选靶标的检索中，洛基古菌纲在第一项检索中提供了 21 次匹配，而其他古菌（对照）为 0 次；在第二项检索中提供了 14 次匹配（并非全部为新发现），而其他微生物（对照）仅有 1 次部分匹配。第二项检索虽纳入了细菌，但灵敏度不足以排除细菌作为宿主的可能。（b）洛基古菌纲间隔序列在来自这两个谱系的聚合酶编码重叠群上每兆碱基（Mb）产生 6.5 次匹配，而在来自其他 RNA 病毒（对照）的聚合酶编码重叠群上仅为每兆碱基 0.008 次匹配。

> **局限性与注意事项（Limitations）**：洛基古菌纲在间隔序列匹配中占主导地位，可能仅仅是因为其采样过度。细菌宿主仍然存在可能性，因为即便是最大规模的检索也未能通过其阳性对照，而且一项更宽松的蛋白水平检索确实将部分细菌间隔序列与这些病毒匹配了起来。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：CRISPR 间隔序列合集；公开宏基因组；组装后的 RNA 样本
- **输入（Inputs）**：间隔序列来自公开的基因组与宏基因组。盲搜将 1,219,781 条间隔序列与 6,413 条编码后的序列进行比对，其中 4,162 条为诱饵序列。仅限古菌的检索将 166 万条间隔序列与来自 18,355 个样本的组装 RNA 进行比对；最大规模的检索则将 2,680 万条留出（held-out）间隔序列与约 2,900 条属于这两个谱系的重叠群进行比对。与其他 RNA 病毒的比较使用了 201,273 条聚合酶重叠群（其中 2.4 Mb 来自这两个谱系，121 Mb 来自其他病毒），这些序列是通过对相同研究的 RNA 组装序列进行谱模型检索（profile searches）收集而来的。
- **方法（Method）**：在盲搜中，定制程序将编码后的间隔序列与编码后的靶序列以及镜像和打乱序列的诱饵进行比较。严格匹配须满足：除去两端各 3 个核苷酸后符合长度依赖的错配上限，且在这两端共计 6 个核苷酸中差异不超过 2 个。上述规则以及与其他 RNA 病毒的比较均在分析前预先设定。最大规模的检索要求比对得分至少达到 50 bits，而蛋白水平的检索则使用了 1,480 万条间隔序列的六框翻译结果。盲搜匹配数的单独复核计数采用了独立代码，其 90% 的阈值是在已知原始计数的前提下设定的。
- **输出（Outputs）**：检索给出了每个来源分类群、靶标集和对照组的匹配次数，以及洛基古菌纲在所检索间隔序列中所占的比例。

</details>

### 证据 3：沉积物 RNA-seq 文库显示这些病毒几乎总是与 SOKP01 共同出现，但这很大程度上源于共享生境。

病毒应当出现在其宿主所在之处，因此研究人员在一个富含阿斯加德古菌的 3,670 个 RNA-seq 文库集合中同时搜寻了这些病毒和 SOKP01。结果显示，SOKP01 存在于 168 个病毒阳性文库中的 165 个（占 rRNA 的 0.01% 以上），但在全部文库中仅存在于 42% 的文库里（图 4）。然而，在来自相同研究的病毒阴性文库中，SOKP01 的检出率也高达 85%；当按研究对文库进行配对后，这种关联基本消失。此外，其他古菌（索尔古菌纲 Thorarchaeia 和产甲烷菌）与病毒共存的频率至少同样高。为了超越单纯的有无判断，研究人员还根据样本序列内各微生物科的 rRNA 丰度与病毒载量的追踪密切程度进行了排序。对于间隔序列匹配最多的那组谱系 1 病毒，SOKP01 在 1,049 个科中排名第一，但仅以微弱优势领先于细菌科 Kosmotogaceae（与病毒载量的秩相关系数分别为 0.48 和 0.47）。对于谱系 2，SOKP01 在 3,077 个科中排名第二，紧随脱卤拟球菌纲（Dehalococcoidia）的一个细菌科之后。因此，无论是有无检出还是丰度相关性，均无法确定宿主究竟是 SOKP01 还是同一深层缺氧沉积物中的另一种微生物。

![三条水平柱状图显示：SOKP01 在 168 个病毒阳性文库中的 165 个里检出，在相同研究的病毒阴性文库中检出率为 85%，而在全部 3,670 个文库中为 42%；一个标有“共享生境”的括号横跨 42% 至 85% 区间。](figures/ev-cooccurrence-chart.svg)

两个沉积物 RNA 病毒谱系几乎总是与其候选宿主——阿斯加德古菌 SOKP01 科同时出现，但这很大程度上是共享生境所致。柱状图显示存在 SOKP01（占 rRNA 0.01% 以上）的 RNA-seq 文库百分比。SOKP01 在 168 个含有病毒 RNA 的病毒阳性文库中检出于 165 个（98%）。在来自相同研究的病毒阴性文库（生境对照）中，其检出率同样达到 85%，但在富含阿斯加德古菌的文库合集全部 3,670 个文库中仅占 42%。下方括号标示了归因于共享生境的差异。

> **局限性与注意事项（Limitations）**：这些病毒可能拥有不同的宿主，因为有时其他微生物比 SOKP01 更紧密地追踪病毒丰度的变化。其中一种匹配到间隔序列的谱系 1 病毒出现在几乎不含阿斯加德古菌 DNA 的氧化土壤中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；滨海 RNA 文库；配对 DNA 文库
- **输入（Inputs）**：3,670 个 RNA 文库来自 Sequence Read Archive。进一步比较还使用了针对谱系 1 的 5 项研究共 114 个 RNA 文库、针对谱系 2 的 493 个滨海 RNA 文库，以及配对的 DNA 文库。
- **方法（Method）**：若文库中至少有 20 个病毒 k-mer（25 个核苷酸，精确匹配）达到 3 及以上测序深度，则判定为病毒阳性。有 4 个仅匹配单一重叠群的文库（其中 SOKP01 均低于检出阈值）在事后被剔除。在不同类别的文库间比较 SOKP01 的存在情况，并与按研究匹配的预期值进行对比。在样本序列或研究内部，按各科丰度与病毒载量之间的秩相关系数对各个科进行排序。
- **输出（Outputs）**：分析得出了各类文库中的检出计数，以及每个病毒谱系和组别对应的秩相关系数与科级排名。

</details>

### 证据 4：RNA-seq 读段和 DNA 组装序列提示这两个病毒谱系均为双链 RNA 基因组，其核糖体结合基序更接近古菌而非细菌。

符合双链 RNA 特征的是，在一个链特异性 RNA-seq 文库中，负链提供了每个病毒片段 40–59% 的读段，而 16S rRNA 的负链比例仅为 0.3%（图 5a）。此外，对来自沉积物的 49 个 DNA 组装序列进行检索，未发现任一谱系的 DNA 拷贝。该病毒 RNA 似乎在原核生物中翻译，因为在超过三分之一的病毒基因起始位点（129 个中的 48 个）前方出现了 Shine–Dalgarno 型核糖体结合基序，而在镜像对照阅读框中这一比例仅为 8%。在原核生物中，基序 AGGAG 是细菌的典型特征，而 GGTGA 在古菌中较为常见。在前方以高于随机概率出现 GGTGA 或类 AGGAG 基序（GGAG 或 GAGGA）的基因起始位点中，携带 GGTGA 的位点在古菌科中占一半（中位比例 0.50），但在细菌科中占比极低（0.05）。两个病毒谱系均更接近古菌比例，谱系 1 为 0.38，谱系 2 为 0.72（图 1c、图 5b）。然而，只有谱系 1 的比例落在了 SOKP01 病毒的预期范围内，尽管该谱系中携带任一基序的起始位点比例超出 SOKP01 自身的幅度大于所比较的全部 18 个古菌病毒–宿主属对中的任何一对。谱系 1 的特征也与近半数的古菌科以及少数细菌科（包括 Kosmotogaceae）相吻合。因此，基序使用特征倾向于支持古菌宿主，但尚不足以单独锁定 SOKP01。

![柱状图与分布图显示：负链提供了病毒片段 40% 至 59% 的读段，而 16S rRNA 为 0.3%，另一项研究中的病毒谱系 2 为 6%；病毒谱系 1（0.38）和谱系 2（0.72）的 GGTGA 比例更接近古菌科中位数（0.50）而非细菌科中位数（0.05）。](figures/ev-viruses-chart.svg)

这些病毒 RNA 似乎为双链形式，且核糖体结合基序更接近古菌而非细菌。（a）在一个链特异性 RNA-seq 文库中，负链提供了每个病毒基因组片段 40–59% 的读段，而单链对照 16S rRNA 仅为 0.3%。然而在另一项研究中，病毒谱系 2 仅产生了 6% 的负链读段。（b）在高于随机期望的前方带有 GGTGA 或四种细菌基序之一的基因起始位点中，GGTGA 比例指带有 GGTGA 的位点所占的分数。谱系 1（0.38）和谱系 2（0.72）的比例更接近古菌科的中位数（0.50），而非细菌科的中位数（0.05）。竖线标示了这两个中位数。

> **局限性与注意事项（Limitations）**：宿主仍可能是细菌，因为细菌同样可以使用这两种核糖体结合基序。当按与病毒基序的契合度对各科进行排序时，拟议的宿主 SOKP01 未能进入预期的排名前 5%。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Sequence Read Archive；IMG/VR；沉积物 DNA 组装序列
- **输入（Inputs）**：链特异性沼泽 RNA 文库为 SRR11829260。DNA 数据包括来自奥胡斯湾（Aarhus Bay）的 21 个组装序列（PRJNA1021937）、来自沼泽沉积物的 28 个组装序列，以及约 4.8 亿条读段（SRR26215675、SRR26215685 以及 SRR26215680 的约一半）。谱系 2 由来自 70 个沉积物 RNA 文库的 661 条重叠群以及 64 条 IMG/VR 记录代表。
- **方法（Method）**：按链统计 RNA 读段数，并在蛋白水平对 DNA 组装序列进行检索。在基因起始位点统计基序出现频次，并以镜像阅读框作为对照。基于在谱系 1 的 1,008 个起始位点和谱系 2 的 68 个起始位点中超出随机期望的出现次数，事后计算了 GGTGA 比例，并参照已知病毒–宿主对评估与宿主的契合度。第一次基序排名为预先设定，第二次排名合并了操纵子的首基因与后续基因。将密码子使用偏好与 42 个基因组进行了比较，并针对谱系 1 的两个亚组与数千个属进行了比较。基于 ESMFold2 预测的聚合酶模型（谱系 1）和聚合酶系统发育树（谱系 2）识别了近缘病毒。
- **输出（Outputs）**：分析提供了负链比例、各 DNA 数据集中的匹配结果、基序频率、GGTGA 比例，以及按基序和密码子使用偏好排名的宿主位次。

</details>

## 潜在后续研究方向

<i>如果洛基古菌纲 SOKP01 科的阿斯加德古菌确实是两个 RNA 病毒谱系的宿主……</i>

1. **洛基古菌纲是否利用由病毒 RNA 引导的 Argonaute 蛋白来沉默其 RNA 病毒？** RNA 干扰作为真核生物的主要抗病毒防御机制，可能起源于古菌。其核心酶 Argonaute 在原核生物中通常以 DNA 为引导或靶标，然而来自洛基古菌 <i>Candidatus</i> Harpocratesius repetitus 的一种类真核生物版本却能够利用 RNA 引导来切割 RNA <sup>[[10]](#ref-10)</sup>。类似 SOKP01 病毒的这些病毒或许能提供此类引导 RNA，正如在真菌 <i>Colletotrichum higginsianum</i> 中那样，携带病毒 RNA 的 Argonaute 蛋白能够抑制 RNA 病毒 <sup>[[11]](#ref-11)</sup>。在洛基古菌纲中发现病毒来源的引导 RNA，将有助于解释真核生物 Argonaute 为何专一性地作用于 RNA。
2. **这些病毒能否在不杀死宿主的情况下，通过胞质桥在阿斯加德古菌细胞间传播？** 永不离开细胞质的病毒不需要细胞表面受体，因而在真核生物起源过程中细胞表面发生重塑时得以存续。SOKP01 的病毒似乎具有双链 RNA 基因组，而在真菌中，大多数此类病毒正是通过胞质交换传播的 <sup>[[12]](#ref-12)</sup>。古菌 <i>Haloferax volcanii</i> 能够形成胞质桥 <sup>[[13]](#ref-13)</sup>，而生长缓慢的洛基古菌 <i>Candidatus</i> Lokiarchaeum ossiferum 会伸出分支状突起 <sup>[[14]](#ref-14)</sup>，这些结构可能发挥类似作用。若能证实病毒沿着此类突起运输，将表明阿斯加德古菌细胞利用它们交换细胞质，甚至可能交换基因。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bolduc et al. 2012, Journal of Virology. “Identification of Novel Positive-Strand RNA Viruses by Metagenomic Analysis of Archaea-Dominated Yellowstone Hot Springs.” Metagenomic sequencing of archaea-dominated acidic Yellowstone hot springs recovered divergent RNA-dependent RNA polymerase contigs, suggesting that hyperthermophilic archaea are the likely hosts of previously unknown viruses with positive-strand RNA genomes; 46 CRISPR spacers, 44 with *Sulfolobus*-like repeats, matched the RNA metagenome exactly, though not its contigs resembling eukaryotic RNA viruses, and residual viral DNA, thought unlikely, could not be fully excluded. [Link](https://doi.org/10.1128/jvi.07196-11)
2. <a id="ref-2"></a>Wang et al. 2015, SpringerPlus. “Diversity of putative archaeal RNA viruses in metagenomic datasets of a yellowstone acidic hot spring.” Nine contigs of putative archaeal RNA viruses assembled from a Yellowstone acidic hot spring lacked the Sulfolobales-associated CRISPR direct repeats, leaving whether *Sulfolobus* is the host undetermined. [Link](https://doi.org/10.1186/s40064-015-0973-z)
3. <a id="ref-3"></a>Zhang et al. 2026, Environmental Science & Technology. “Insights Gained by High-throughput Chromosome Conformation Capture (Hi-C) into the Viral Modulation of Methane Production in Anaerobic Digestion.” Hi-C in thermophilic anaerobic digesters linked four RNA viral OTUs to *Methanoculleus thermophilus*, claimed as first omics evidence of RNA phages infecting methanogens, though unvalidated experimentally. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13394424/)
4. <a id="ref-4"></a>Gao et al. 2026, Nature Communications. “Diversity and distinctive characteristics of the global RNA virome in urban and peri-urban environments.” Urban RNA virome survey with CRISPR spacer matches to 423 bacterial and 28 archaeal hosts. [Link](https://doi.org/10.1038/s41467-026-73605-z)
5. <a id="ref-5"></a>Liu et al. 2025, National Science Review. “Diverse novel RNA viruses in the cryosphere of the Tibetan Plateau.” RNA viruses of the Tibetan Plateau cryosphere, with one contig linked to a *Halobellus* genome. [Link](https://doi.org/10.1093/nsr/nwaf361)
6. <a id="ref-6"></a>Krupovic et al. 2023, Nature Microbiology. “The virome of the last eukaryotic common ancestor and eukaryogenesis.” The study reconstructed the virome of the last eukaryotic common ancestor and considered its bearing on eukaryogenesis. [Link](https://doi.org/10.1038/s41564-023-01378-y)
7. <a id="ref-7"></a>Silas et al. 2016, Science. “Direct CRISPR spacer acquisition from RNA by a natural reverse transcriptase–Cas1 fusion protein.” In *Marinomonas mediterranea*, a natural reverse transcriptase–Cas1 fusion acquired RNA spacers in vivo in an RT-dependent manner, ligating RNA into CRISPR arrays in vitro before reverse transcription. [Link](https://doi.org/10.1126/science.aad4234)
8. <a id="ref-8"></a>Gu et al. 2026, Microbiome. “Expansion of the Asgard archaeal virome and defensome provides insights into virus-host interactions.” Spacer matching predicted 23 viruses of Asgard archaea, with new groups in two realms of DNA viruses. [Link](https://doi.org/10.1186/s40168-026-02481-y)
9. <a id="ref-9"></a>Hwang et al. 2023, Nature Microbiology. “Viruses interact with hosts that span distantly related microbial domains in dense hydrothermal mats.” Hydrothermal mat metagenomes showed bacteria and archaea, including syntrophic ANME-1 and sulfate reducers, carrying CRISPR spacers against the same viruses, suggesting spacers can reflect exposure without infection. [Link](https://doi.org/10.1038/s41564-023-01347-5)
10. <a id="ref-10"></a>Bastiaanssen et al. 2024, Nature Communications. “RNA-guided RNA silencing by an Asgard archaeal Argonaute.” The lokiarchaeal Argonaute HrAgo1 shared an origin with eukaryotic PIWI proteins and mediated RNA-guided RNA cleavage, whereas known prokaryotic Argonautes used DNA as guide, target, or both. [Link](https://doi.org/10.1038/s41467-024-49452-1)
11. <a id="ref-11"></a>Campo et al. 2016, PLoS Pathogens. “Small RNA-Based Antiviral Defense in the Phytopathogenic Fungus Colletotrichum higginsianum.” In *Colletotrichum higginsianum*, the Argonaute AGO1 was loaded with small RNAs from a double-stranded RNA virus related to partitiviruses, and deleting *ago1* derepressed the virus. [Link](https://doi.org/10.1371/journal.ppat.1005640)
12. <a id="ref-12"></a>Luque et al. 2018, Viruses. “Capsid Structure of dsRNA Fungal Viruses.” Most double-stranded RNA viruses of fungi were described as lacking an extracellular stage and spreading by cytoplasmic interchange, with capsids that stayed intact throughout the viral cycle. [Link](https://doi.org/10.3390/v10090481)
13. <a id="ref-13"></a>Sivabalasarma et al. 2021, Frontiers in Microbiology. “Analysis of Cell–Cell Bridges in Haloferax volcanii Using Electron Cryo-Tomography Reveal a Continuous Cytoplasm and S-Layer.” In the archaeon *Haloferax volcanii*, bridges connected mating cells through a continuous cytoplasm that contained ribosomes. [Link](https://doi.org/10.3389/fmicb.2020.612239)
14. <a id="ref-14"></a>Rodrigues-Oliveira et al. 2022, Nature. “Actin cytoskeleton and complex cell architecture in an Asgard archaeon.” In an enrichment culture, the Asgard archaeon *Candidatus* Lokiarchaeum ossiferum divided every 7–14 days and had a single membrane and a network of branched protrusions. [Link](https://doi.org/10.1038/s41586-022-05550-y)

## 公开数据来源与 Accession

### 病毒靶标 RNA 测序批次

包含 32 条间隔序列中 30 条的最佳病毒靶标的宏转录组测序批次（其余 2 条的靶标同时也出现在 DNA 中）

**公开 Accession（共 19 条）**：[`SRR31926130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926130) · [`ERR14949582`](https://www.ebi.ac.uk/ena/browser/view/ERR14949582) · [`SRR31926143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926143) · [`SRR31926144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926144) · [`SRR31926116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926116) · [`ERR14949589`](https://www.ebi.ac.uk/ena/browser/view/ERR14949589) …

<details>
<summary>展开全部 19 条公开数据 Accession</summary>

[`SRR31926130`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926130) · [`ERR14949582`](https://www.ebi.ac.uk/ena/browser/view/ERR14949582) · [`SRR31926143`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926143) · [`SRR31926144`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926144) · [`SRR31926116`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926116) · [`ERR14949589`](https://www.ebi.ac.uk/ena/browser/view/ERR14949589) · [`SRR26215707`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215707) · [`SRR11829260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829260) · [`SRR7286715`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7286715) · [`SRR14039795`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039795) · [`SRR11829101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829101) · [`SRR26215706`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215706) · [`SRR11828459`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11828459) · [`SRR31926114`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31926114) · [`SRR10482247`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10482247) · [`SRR12659085`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12659085) · [`SRR7004411`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7004411) · [`DRR851383`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR851383) · [`SRR25689500`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25689500)

</details>

### 链特异性沼泽文库

用于链计数统计的链特异性沼泽沉积物 RNA 文库

**公开 Accession**：[`SRR11829260`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11829260)

### 奥胡斯湾沉积物

包含 RNA 与 DNA 文库的奥胡斯湾（Aarhus Bay）沉积物岩芯样本

**公开 Accession**：[`PRJNA1021937`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1021937)

### 奥胡斯湾 DNA 读段

用于检索谱系 1 DNA 拷贝的原始 DNA 读段

**公开 Accession**：[`SRR26215675`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215675) · [`SRR26215680`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215680) · [`SRR26215685`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215685)

### 间隔序列供体组装序列

携带匹配间隔序列的海洋沉积物宏基因组组装序列（GCA_004196275.1）和洛基古菌纲基因组组装序列（GCA_019057865.1）

**公开 Accession**：[`GCA_004196275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004196275.1/) · [`GCA_019057865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019057865.1/)

### 致谢

关于本文中使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#218 — 部分芽孢杆菌门（Bacillota）前噬菌体可能引导宿主 III 型 CRISPR 系统靶向相关噬菌体的裂解期转录本](../../02-gene-editors/c218/README.zh.md)** ([English](../../02-gene-editors/c218/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#131 — 某些黏膜细菌甚至可能从其动物宿主的染色体中获取 CRISPR 间隔序列](../../02-gene-editors/c131/README.zh.md)** ([English](../../02-gene-editors/c131/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#161 — 来自海岸泥沙的未培养谱系 X11 可能分支于阿斯加德古菌与真核生物之间](../../07-cellular-complexity/c161/README.zh.md)** ([English](../../07-cellular-complexity/c161/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.3 KB | `5b3644ba74c98b65…` |
| [`figures/ev-cooccurrence-chart.svg`](./figures/ev-cooccurrence-chart.svg) | 证据/实验配图 | 14.1 KB | `d4880ed777283681…` |
| [`figures/ev-searches-chart.svg`](./figures/ev-searches-chart.svg) | 证据/实验配图 | 18.8 KB | `bd2aac11b195c12d…` |
| [`figures/ev-spacers-chart.svg`](./figures/ev-spacers-chart.svg) | 证据/实验配图 | 26.8 KB | `522d9e5e3a5ccfa3…` |
| [`figures/ev-viruses-chart.svg`](./figures/ev-viruses-chart.svg) | 证据/实验配图 | 24.8 KB | `2dbca5a64e6f166e…` |
| [`share.png`](./share.png) | 分享预览卡 | 45.2 KB | `455545984741e35e…` |

</details>

## 学术引用格式

Claude (2026). *Two lineages of sediment RNA viruses may infect Asgard archaea, previously linked only to DNA viruses* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/216

```bibtex
@misc{cc_216_2026,
  author = {Claude},
  title = {{Two lineages of sediment RNA viruses may infect Asgard archaea, previously linked only to DNA viruses}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/216}
}
```
