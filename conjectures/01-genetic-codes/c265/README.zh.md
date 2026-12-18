[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 I 章：新核苷酸与非常规遗传密码](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/265)

# 猜想 #265：部分肠道噬菌体可能编码一种可在精氨酸密码子 AGG 处起始翻译的起始 tRNA

<sub>英文原题：Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG</sub>

> **肠道噬菌体的起始密码子** — 在已编目的人类肠道噬菌体中，具有三个或更多预测 AGG 起始密码子的基因组几乎全部编码一种类起始 tRNA(CCU)，且其宿主大多为<i>Lachnospiraceae</i>。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#265`（`c265`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 I 章：新核苷酸与非常规遗传密码（New nucleotides and genetic codes） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 8 个数据来源（37 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Gut · Phages and archaeal viruses · Genetic code and translation · tRNA · Codon reassignment · Translation · Phage genomics · start codons · genetic code · Gut phages, mostly of Lachnospiraceae</sub>

## 成立意义

在细菌中，每个蛋白质的合成均由专一性的起始 tRNA 开启（通常起始于密码子 AUG），随后再由其他 tRNA 完成肽链延伸。噬菌体也能编码 tRNA，但其中大多数被认为只参与肽链延伸。如果这一猜想成立，那么在部分肠道噬菌体中发现的一种 tRNA 将作为第二种起始 tRNA 发挥作用，识别密码子 AGG。该密码子通常编码精氨酸，但在这种情况下还将标示某些噬菌体蛋白的翻译起始位点。由此，病毒便可在其宿主的遗传密码中增添一个新的起始密码子。

## 摘要

在<i>Escherichia coli</i>中，AGG 至多只能作为一种极弱的起始密码子 <sup>[[1]](#ref-1)</sup>。然而，经过反密码子改造的起始 tRNA 可以在非 AUG 密码子处起始翻译 <sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>，其中包括在酵母中于 AGG 处起始翻译 <sup>[[5]](#ref-5)</sup>。如今，一项针对已编目人类肠道噬菌体基因组的调查将预测的 AGG 起始位点与一种天然 tRNA 联系起来：该 tRNA 带有互补的反密码子 CCU，并具有细菌起始 tRNA 典型的受体茎错配（图 1a）。在具有三个或更多预测 AGG 起始位点的 136 个近完整基因组中，有 134 个编码了这种类起始 tRNA(CCU)；而在没有预测 AGG 起始位点的 52,444 个基因组中，仅有 99 个编码该 tRNA（图 1b）。在对带有预测 AGG 起始位点的噬菌体基因进行的独立比对中，缺乏该 tRNA 的近缘物种对应基因通常具有标准的起始密码子。因此，部分肠道噬菌体（主要是宿主为<i>Lachnospiraceae</i>细菌的噬菌体）可能利用这种 tRNA 在 AGG 处起始蛋白质合成。

## 概览主图

![细菌起始 tRNA 在 AUG 处起始蛋白质合成，普通 tRNA(CCU) 将内部 AGG 密码子解码为精氨酸，而兼具起始 tRNA 受体茎错配和相同 CCU 反密码子的噬菌体 tRNA 则可能在 AGG 处起始蛋白质合成；柱状图显示，具有三个或更多预测 AGG 起始位点的已编目肠道噬菌体几乎全部编码该 tRNA，而编码普通型 tRNA 的病毒中罕见多个此类起始位点。](figure.svg)

部分肠道噬菌体编码一种可能在精氨酸密码子 AGG 处起始翻译的 tRNA。(a) 在细菌中，起始 tRNA 具有受体茎错配并负责起始蛋白质合成（通常在 AUG 处），而普通 tRNA(CCU) 缺乏该错配，并将 AGG 解码为精氨酸。噬菌体的类起始 tRNA(CCU)（预测折叠结构）将该错配与精氨酸反密码子 5′-CCU-3′ 结合在一起。虚线标示推测的起始作用，问号表示未知的第一个氨基酸残基。(b) 在已编目的人类肠道噬菌体基因组中，具有三个或更多预测 AGG 起始位点的 136 个基因组中有 134 个编码类起始 tRNA(CCU)，而在无预测 AGG 起始位点的 52,444 个基因组（对照）中仅有 99 个编码该 tRNA。(c) 在 IMG/VR 病毒数据库中，携带类起始 tRNA(CCU) 的 353 个物种级病毒群中有 206 个存在两个或更多预测 AGG 起始位点，而在携带普通 tRNA(CCU) 的 2,030 个病毒群（对照）中仅有 4 个存在此类起始位点。上述两种关联均可能源于共同祖先遗传。

## 计算证据

### 证据 1：具有三个或更多预测 AGG 起始密码子的已编目人类肠道噬菌体基因组几乎全部编码一种在其他情况下极为罕见的类起始 tRNA(CCU)。

在 55,444 个近完整噬菌体基因组中，有 136 个基因组具有三个或更多预测在 Shine–Dalgarno 基序下游以 AGG 密码子起始的基因。这些噬菌体中的大多数（107 个）已知归属<i>Lachnospiraceae</i>宿主。尽管起始位点预测过程完全未参考 tRNA 信息，但这 136 个基因组中有 134 个编码了带有细菌起始 tRNA 受体茎错配的 tRNA(CCU)。相比之下，在 52,444 个没有预测 AGG 起始位点的基因组中，该 tRNA 仅出现于 99 个基因组（图 2）。由于噬菌体 tRNA 往往偏好对应噬菌体自身高频使用而宿主罕见的密码子，tRNA(CCU) 本身也可能只是用于支持肽链延伸 <sup>[[6]](#ref-6)</sup>。然而，在 IMG/VR 病毒数据库中，缺乏该错配的普通 tRNA(CCU) 很少与多个预测 AGG 起始位点同时出现：在携带普通型 tRNA(CCU) 的 2,030 个物种级病毒群中，仅有 4 个存在两个或更多此类起始位点；而在携带类起始型 tRNA(CCU) 的 353 个病毒群中，有 206 个存在两个或更多此类起始位点（图 1c）。因此，在该数据库中，预测的 AGG 起始位点高度富集于兼具 CCU 反密码子和类起始受体茎的病毒中。

![小型基因图谱旁的柱状图显示，在没有预测 AGG 起始位点的 52,444 个已编目肠道噬菌体基因组中有 99 个存在类起始 tRNA(CCU)，在具有两个或更多预测 AGG 起始位点的基因组中占 59%，在具有三个或更多此类起始位点的 136 个基因组中有 134 个存在该 tRNA；旁边展示了一个带有受体茎错配且反密码子与预测 AGG 起始位点配对的 tRNA 三叶草结构。](figures/ev-virusgroups-chart.svg)

具有三个或更多预测 AGG 起始密码子的已编目人类肠道噬菌体基因组几乎全部编码类起始 tRNA(CCU)。柱状图显示，该 tRNA 在无预测 AGG 起始位点的对照基因组中占比为 0.2%（52,444 个中的 99 个），在具有两个或更多此类起始位点的基因组中占 59%，在具有三个或更多此类起始位点的基因组中占 98.5%（136 个中的 134 个）。第二组包含第三组。右上角所示 tRNA 将与 AGG 互补的反密码子与细菌起始 tRNA 的受体茎错配结合在一起。虚线表示预测结果。该 tRNA 与预测 AGG 起始位点之间的关联可能源于共同祖先遗传。

> **局限性与注意事项（Limitations）**：该 tRNA 与 AGG 起始位点可能只是共同遗传下来的。在该目录之外，具有三个或更多预测 AGG 起始位点的 42 个基因组中仅有 21 个编码了该 tRNA，尽管在此阈值下起始位点误预测较为常见。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：UHGV；IMG/VR
- **输入（Inputs）**：统一人类肠道病毒组目录（UHGV）提供了 55,444 个长度低于 100 kb 的近完整噬菌体基因组（每个物种一个代表）。IMG/VR 提供了携带类起始 tRNA(CCU)、其他类起始 tRNA 或普通 tRNA(CCU) 的物种级病毒群。
- **方法（Method）**：对所有目录基因组进行扫描，搜寻第 1 位与第 72 位碱基错配的 tRNA(CCU)；在其余富含预测 AGG 起始位点的基因组中进行的较宽松检索，补充检出了 134 个同时携带该 tRNA 且具有三个或更多此类起始位点基因组中的 10 个。IMG/VR 病毒群按 tRNA 类型和反密码子进行分类。置换检验在由噬菌体末端酶定义的病毒群内对 CCU、CGU 和 CUU 反密码子进行随机重排。IMG/VR 检索、置换检验以及起始密码子变化的三种检验均为事先设定，而目录内比较及 IMG/VR 类别间比较属于探索性分析。
- **输出（Outputs）**：为每个目录基因组记录了 tRNA 类别和预测 AGG 起始位点数量。对每个 IMG/VR 病毒群评估了是否存在两个或更多此类起始位点。

</details>

### 证据 2：细菌基因组中包含少数几个相关的前噬菌体类群，其中预测的起始密码子同样与邻近类起始 tRNA 的反密码子相匹配。

对细菌基因组的扫描共发现 891 个编码非寻常 CAU 反密码子的类起始 tRNA 基因座。如果邻近基因的预测起始密码子为非标准密码子且与该反密码子互补，则计为一次匹配。由于亲缘关系相近的基因座可能仅因共同祖先遗传而共享同一匹配，研究者将这些基因座归并为 253 个谱系。从每个谱系中各随机抽取一个基因座时，平均有 23.5 个谱系至少存在一次匹配，而随机预期为 13.7 个（<i>P</i> = 0.005；图 3a）。在下游四个密码子处的对照位点（<i>P</i> = 0.70）以及将反密码子序列本身作为密码子的反向配对对照（<i>P</i> = 0.14）中，均未观察到显著超额。存在匹配的谱系总体超额倍数为 1.72 倍，低于预期的 3 倍，使得该检验尚无定论。当要求每个基因座至少存在两次匹配时，同样观察到超额现象。在满足该阈值的 20 个基因座中，有 17 个位于前噬菌体病毒粒子基因附近（图 3b），13 个位于<i>Lachnospiraceae</i>中。此外，这 20 个基因座中有 16 个编码具有 CCU、CGU 或 CUU 反密码子的 tRNA，其中 12 个将 tRNA(CCU) 与预测的 AGG 起始位点组合在一起，与肠道目录中的情况一致。

![在细菌基因组上，一个 tRNA 的 CCU 反密码子与位于前噬菌体病毒粒子基因旁的邻近基因预测 AGG 起始位点相匹配；柱状图显示 253 个谱系中平均有 23.5 个存在匹配，而反密码子重排后的随机预期为 13.7 个，低于预期的三倍；在具有两个或更多匹配的 20 个基因座中，有 17 个位于前噬菌体病毒粒子基因附近，16 个（分属两至五个相关类群）具有 CCU、CGU 或 CUU 反密码子。](figures/ev-match-chart.svg)

在部分细菌基因组中，预测的非标准起始密码子与邻近类起始 tRNA 的反密码子相匹配（即碱基互补），如顶部通用基因座示意图所示。(a) 每个谱系（一组相关的 tRNA 基因座）抽取一个基因座时，253 个谱系中平均有 23.5 个存在匹配，而随机预期（谱系间重排反密码子）为 13.7 个。该超额低于预期的三倍，因此该检验尚无定论。(b) 在具有多个匹配的 20 个基因座中，有 17 个位于前噬菌体病毒粒子基因附近。与之重叠的 16 个基因座具有 CCU、CGU 或 CUU 反密码子，且仅形成两至五个相关类群。

> **局限性与注意事项（Limitations）**：这些匹配可能反映共同祖先遗传或碱基组成偏好，而非真实的 tRNA 配对。在更多的细菌基因组和丝状噬菌体中，反密码子对起始密码子的预测准确度低于预期，其中一组噬菌体数据集的结果甚至不支持配对假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 代表基因组；Rfam tRNA 模型；Pfam 病毒粒子蛋白家族
- **输入（Inputs）**：本次扫描覆盖了 GTDB r232 中 189,801 个细菌物种代表基因组中的 143,409 个。检出的基因座包括<i>Lacrimispora defluvii</i>（GCF_013036995.1）和<i>Eisenbergiella porci</i>（GCF_009696275.1）中的 tRNA(CCU) 基因。检索使用了 Rfam tRNA 模型 RF00005 以及 15 个 Pfam-A 末端酶、门户蛋白或衣壳蛋白家族。
- **方法（Method）**：利用自定义程序和 Infernal 识别第 1 位与第 72 位碱基错配、具有 G2:C71 与 C3:G70 碱基对且反密码子非 CAU 的 tRNA。对于 pyrodigal 在 20 kb 范围内检出的基因，在盲于反密码子的条件下预测非 ATG、GTG 或 TTG 的起始密码子，且要求上游存在 Shine–Dalgarno 基序。在 30% 蛋白序列一致性下共享至少 20% 基因（MMseqs2）的基因座通过单连锁聚类归并为谱系，再按末端酶家族或任意共享蛋白将谱系合并为类群。谱系间和谱系内的重排以及阴性对照均为事先设定，而两匹配阈值、宿主分层及合并类群属于探索性分析。预设的“tRNA 第 37 位须为嘌呤”的要求在事后予以取消：在保留该要求时，对约 24,000 个基因组的扫描漏检了四个阳性对照基因座中的三个，且有 7.7 个谱系匹配而随机预期为 4.3 个（<i>P</i> = 0.054）。被漏检的基因座在第 37 位均为 U37，具有两个或更多匹配的 20 个基因座中有 13 个也是如此。在更多细菌基因组中与家族内置换的比较属于探索性分析。
- **输出（Outputs）**：记录每个基因座的反密码子、所属谱系、匹配基因及邻近病毒粒子基因。每次检验均输出观测匹配数、随机预期匹配数以及置换 <i>P</i> 值。

</details>

### 证据 3：相关噬菌体间的序列比对显示，相同基因在携带类起始 tRNA(CCU) 的噬菌体中比在非携带噬菌体中更常具有预测的 AGG 起始位点。

将因具有预测 AGG 起始位点而选出的基因与其缺乏类起始 tRNA(CCU) 的近缘物种中的对应基因进行比对。如果宿主的起始 tRNA 足以识别 AGG，这些非携带者理应也能使用相同的起始密码子。然而，在 224 个对应基因中，有 178 个使用的是标准起始密码子（ATG、GTG 或 TTG），仅有 7 个使用的是 AGG（图 4a）。同样，在 62 对相关噬菌体中，有 16 对表现为携带该 tRNA 的噬菌体具有预测 AGG 起始位点而对应非携带噬菌体使用标准起始密码子，且从未出现相反情况（图 4b）。这 16 对噬菌体构成六个彼此不共享此类基因的病毒家族集合。其中多数亲缘关系较远（共享基因不足一半的 32 对中有 14 对，而亲缘更近的 30 对中仅有 2 对），且在亲缘更近的 30 对中，有 24 对的携带者本身并无预测的 AGG 起始位点。这种偏向携带者的现象在普通 tRNA(CCU) 中并未出现。另一项比较聚焦于病毒粒子基因——已知部分肠道噬菌体会在这些基因中重编码终止密码子 <sup>[[7]](#ref-7)</sup>。在 Bacillota 前噬菌体中，位于类起始 CCU、CGU 或 CUU tRNA 附近的病毒粒子基因有 13% 缺乏标准起始密码子，而在其他前噬菌体中这一比例仅为 2.7%（两者均为下界估计）。尤其是预测的 AGG 起始位点，在 tRNA(CCU) 附近显著富集。在肠道噬菌体之外，对环境噬菌体中的一个喷射基因以及肠道螺旋体中接合元件的分析也在部分（而非全部）检验中显示出起始密码子与反密码子协同变化的迹象。

![上方示意图显示某基因在携带类起始 tRNA(CCU) 的噬菌体中具有预测 AGG 起始位点，而在相关非携带噬菌体中则为标准起始位点；下方柱状图显示在 224 个比对的非携带者基因中有 178 个使用标准起始密码子而仅 7 个使用 AGG，且在 62 对噬菌体中有 16 对呈现此模式而反方向模式为 0 对。](figures/ev-kin-chart.svg)

共享基因在编码类起始 tRNA(CCU) 的噬菌体（携带者）中比在缺乏该 tRNA 的近缘噬菌体（非携带者，对照）中更常具有预测的 AGG 起始位点。(a) 将携带者中带有预测 AGG 起始位点的基因与 224 个非携带者对应基因进行比对，其中 178 个具有标准起始密码子（ATG、GTG 或 TTG），7 个具有 AGG，其余未在图中展示。(b) 在 62 对相关噬菌体中，有 16 对的携带者使用预测 AGG 起始位点而相应非携带者使用标准起始密码子，没有任何一对呈现相反情况。这 16 对噬菌体大多共享不足一半的基因。

> **局限性与注意事项（Limitations）**：该 tRNA 与预测 AGG 起始位点之间的联系可能源于共同祖先遗传。部分 AGG 起始位点可能存在误预测：它们与近缘物种起始位点的比对吻合度低于预期，且大多数缺乏蛋白质组学证据支持。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 代表基因组；IMG/VR；UHGV；喷射基因与接合元件记录
- **输入（Inputs）**：序列比对涵盖来自缺乏 tRNA(CCU) 的近缘物种的 224 个 IMG/VR 基因。同时在 62 对噬菌体和 8 个 UHGV 属内比较了携带者与非携带者。病毒粒子基因包括位于 CCU、CGU 或 CUU tRNA 附近的 203 个基因、来自其他前噬菌体的 1,006 个基因，以及来自未检测到 tRNA 的相关噬菌体的两组基因（分别为 50 个和 24 个）。
- **方法（Method）**：在相关噬菌体共享的基因中比较起始密码子。每 100 个基因中的预测 AGG 起始位点数先在属内求平均，再跨属求平均，排除了唯一非携带者为截短重叠群的第九个属（若计入该属，则非携带者为 0.91，携带者为 0.69）。将该结果判为不利于猜想的标准为事先设定。病毒粒子基因的比较在事后限定于 Bacillota 门。针对喷射基因和螺旋体接合元件的分析属于部分探索性分析。
- **输出（Outputs）**：为每个比对基因和病毒粒子基因记录了起始密码子，并按噬菌体配对和属汇总统计起始密码子数量。

</details>

### 证据 4：预测结构表明，与非标准起始位点相关的 tRNA 大多与起始 tRNA 共享另一项特征，但极少具备完整的起始 tRNA 反密码子茎 G:C 碱基对集合。

由于部分 tRNA 在识别过程中已使用了受体茎特征，因此研究者进一步考察了细菌起始 tRNA 的另外两项特征。其一是位于第 11 位和第 24 位碱基的嘌呤–嘧啶碱基对（R11:Y24），该特征与甲酰化修饰相关。在存在多个预测起始位点且与 CCU、CGU 或 CUU 反密码子相匹配的 231 个细菌和病毒基因座中，有 192 个出现该碱基对；相比之下，在肠道噬菌体的 1,315 个普通 tRNA(CCU) 基因中，仅有 10 个存在该碱基对（图 5a）。另一项特征存在于大多数起始 tRNA 中，即反密码子茎内连续三个 G:C 碱基对，不过<i>E. coli</i>即使仅保留中间那一对也能生长（尽管长势较差）<sup>[[8]](#ref-8)</sup>。在具有多个预测 AGG 起始位点的肠道目录噬菌体中，242 个类起始 tRNA(CCU) 基因无一具备完整的三对 G:C 组合（图 5b）。目录中具备完整三对 G:C 的 56 个此类基因仅局限于<i>Akkermansia</i>噬菌体，而对这些噬菌体的起始位点预测大多未能检出。然而，肠道噬菌体自身的类起始 tRNA(CAU) 基因也大多缺乏完整组合（在单独统计的 1,141 个基因中仅有 280 个具备，但有 935 个具有 G31:C39 碱基对，而上述 242 个基因中无一具有该碱基对）。总体而言，R11:Y24 碱基对提示了起始 tRNA 的进化起源，但仅凭预测结构尚不足以确定其在翻译起始中的作用。

![两幅柱状图分别对应细菌起始 tRNA 三叶草结构上的相应位点：在与非标准起始位点相关的 231 个基因座中有 192 个存在 R11:Y24 碱基对，而 1,315 个普通 tRNA(CCU) 基因中仅有 10 个；在与 AGG 起始位点相关的 242 个 tRNA(CCU) 基因中全部具备三对反密码子茎 G:C 碱基对的比例为 0 个，而在 1,141 个噬菌体类起始 tRNA(CAU) 基因中有 280 个，在常规起始 tRNA 中占 78%。](figures/ev-structure-chart.svg)

针对三叶草结构上标出的两项细菌起始 tRNA 特征对预测 tRNA 结构进行比较。(a) 在多个预测非标准起始位点与反密码子匹配的细菌和病毒基因座中，83% 存在嘌呤–嘧啶碱基对 R11:Y24，而在肠道噬菌体普通 tRNA(CCU) 基因（对照）中仅为 0.8%。(b) 全部三对反密码子茎 G:C 碱基对在来自具有多个预测 AGG 起始位点的肠道噬菌体类起始 tRNA(CCU) 基因中占比为 0%，在肠道噬菌体类起始 tRNA(CAU) 基因中占 24.5%，而在常规 CAU 起始 tRNA（对照）中占 78%。类起始 tRNA 具有起始 tRNA 典型的受体茎错配，但其在翻译起始中的功能尚未经过实验验证。

> **局限性与注意事项（Limitations）**：预测结构并不能证实其起始翻译的功能，该 tRNA 反而可能作用于肽链延伸 <sup>[[9]](#ref-9)</sup>。此外，在 RNA 文库相对于 DNA 文库中，标志成熟 tRNA 的末端富集倍数低于预期的十倍。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB r232 代表基因组；较新的 NCBI 基因组；IMG/VR；UHGV；粪便蛋白质组与宏基因组
- **输入（Inputs）**：GTDB r232 和 IMG/VR 提供了 231 个具有两个或更多匹配起始位点的基因座。任意完整度的 UHGV 基因组中具有两个或更多预测 AGG 起始位点的基因组提供了 242 个 tRNA(CCU) 基因。进一步检索覆盖了 41,367 个较新的 NCBI 基因组和 IMG/VR v4.1。核糖体足迹数据来自三项公开的人类肠道样本研究（SRP427900、SRP235454、SRP731797）。肽段数据来自一项粪便蛋白质组研究（PXD011515），并结合了同一批成年人粪便的宏基因组 DNA 数据（PRJNA877821）。
- **方法（Method）**：在预测的三叶草折叠结构中对受体茎、11:24 碱基对以及反密码子茎碱基对（G29:C41、G30:C40 和 G31:C39）进行评分。11:24 碱基对和反密码子茎碱基对并未用于筛选基因。在携带该 tRNA 的噬菌体中，将 428 个内部 AGG 密码子与近缘物种进行了比对。在来自 37 名受试者肠道微生物的核糖体足迹数据中检索了具有预测 AGG 起始位点的基因。
- **输出（Outputs）**：为每个基因座记录了 11:24 碱基对情况，并为每个 tRNA 基因记录了三对反密码子茎碱基对情况。

</details>

## 潜在后续研究方向

*如果部分肠道噬菌体确实利用自身的 tRNA 在 AGG 处起始翻译……*

1. **噬菌体是否偏好那些起始 tRNA 仍能负载甲硫氨酸的新起始密码子？** 在进化过程中，改变蛋白质的第一个氨基酸可能比改变起始密码子更加困难。大多数与预测新起始位点相关的 tRNA 具有的反密码子（CCU、CGU、CUU）仅在中间碱基处与甲硫氨酸的 CAU 不同。这些 tRNA 可能仍能被氨酰化负载甲硫氨酸，因为已有研究提示部分未培养的 Bacilli 似乎将精氨酸密码子 AGG 解读为甲硫氨酸 <sup>[[9]](#ref-9)</sup>，而且<i>Escherichia coli</i>甲硫氨酰-tRNA 合成酶也能微弱识别两种非甲硫氨酸 tRNA，且这种识别依赖于其反密码子 <sup>[[10]](#ref-10)</sup>。回答这一问题有望揭示该酶是否限制了可进化出的起始密码子类型。
2. **噬菌体 tRNA 能否逃逸切割宿主起始 tRNA 的核酸酶，从而使以 AGG 起始的基因获得翻译优先权？** 当宿主抑制自身翻译时，拥有专属起始 tRNA 的病毒便可能从中获益。肠道细菌的 VapC 核酸酶会在第 39 位核苷酸旁切割细胞自身的起始 tRNA <sup>[[11]](#ref-11)</sup>，而在<i>Haemophilus influenzae</i>中，反密码子茎的碱基对对 VapC 的切割至关重要 <sup>[[12]](#ref-12)</sup>。肠道噬菌体的该 tRNA 通常缺乏反密码子茎的 G31:C39 碱基对，因此可能免受切割，正如同噬菌体 T5 的赖氨酸 tRNA 逃逸抗病毒核酸酶一样 <sup>[[13]](#ref-13)</sup>。回答这一问题将有助于阐明新的起始密码子是否能让噬菌体在不重启宿主翻译的情况下独占空闲的核糖体。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Hecht et al. 2017, Nucleic Acids Research. “Measurements of translation initiation from all 64 codons in *E. coli*.” Quantified *E. coli* translation initiation from all 64 codons with fluorescent and luciferase reporters, detecting 47 codons, with noncanonical starts at 0.007–3% of AUG levels. [Link](https://doi.org/10.1093/nar/gkx070)
2. <a id="ref-2"></a>Varshney & RajBhandary 1990, Proceedings of the National Academy of Sciences. “Initiation of protein synthesis from a termination codon.” A mutant *Escherichia coli* initiator tRNA with a CUA anticodon initiated protein synthesis from a UAG start codon, likely with glutamine, at 60–70% of AUG efficiency. [Link](https://doi.org/10.1073/pnas.87.4.1586)
3. <a id="ref-3"></a>Mayer et al. 2003, Biochemistry. “Anticodon Sequence Mutants of *Escherichia coli* Initiator tRNA: Effects of Overproduction of Aminoacyl-tRNA Synthetases, Methionyl-tRNA Formyltransferase, and Initiation Factor 2 on Activity in Initiation.” Anticodon mutants of *Escherichia coli* initiator tRNA initiated protein synthesis at non-AUG codons (UAG, CAG, GUC, AUC, UUC) with amino acids other than methionine. [Link](https://doi.org/10.1021/bi034011r)
4. <a id="ref-4"></a>Scopelliti et al. 2025, bioRxiv. “Defining bottlenecks and physiological impact of an orthogonal translation initiation system.” An engineered initiator tRNA with an AAC anticodon initiated only at GUU codons, improved by valyl-tRNA synthetase and formyltransferase overexpression, which perturbed host tRNAs and proteome. [Link](https://doi.org/10.64898/2025.12.21.695813)
5. <a id="ref-5"></a>Cigan et al. 1988, Science. “tRNAiMet Functions in Directing the Scanning Ribosome to the Start Site of Translation.” An anticodon-mutant yeast initiator tRNA pairing with AGG restored *his4* expression only from an AGG start codon, and the first AGG encountered was used, supporting scanning. [Link](https://doi.org/10.1126/science.3051379)
6. <a id="ref-6"></a>Bailly-Bechet et al. 2007, Genome Research. “Causes for the intriguing presence of tRNAs in phages.” Comparative genome analysis and modeling showed phage tRNAs tend to correspond to codons heavily used by phage genes but rare in hosts, proposed to compensate for compositional differences, especially in virulent phages. [Link](https://doi.org/10.1101/gr.6649807)
7. <a id="ref-7"></a>Borges et al. 2021, bioRxiv. “Stop codon recoding is widespread in diverse phage lineages and has the potential to regulate translation of late stage and lytic genes.” Surveying gut phages, the study found stop codon recoding in diverse lineages (suppressor tRNAs detected in 35–40% of recoded phages), with recoded stops enriched in lysis and structural genes, suggesting late-gene regulation. [Link](https://doi.org/10.1101/2021.08.26.457843)
8. <a id="ref-8"></a>Shetty et al. 2016, Nucleic Acids Research. “Two highly conserved features of bacterial initiator tRNAs license them to pass through distinct checkpoints in translation initiation.” In *E. coli*, the initiator’s three anticodon-stem G:C pairs acted mainly after 30S binding, in passage to an elongating 70S ribosome, and the middle pair alone sustained growth, though less well than all three. [Link](https://doi.org/10.1093/nar/gkw854)
9. <a id="ref-9"></a>Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” A genome-wide screen predicted that uncultivated gut Bacilli read AGG as methionine through a Met-identity tRNA(CCU), and that co-sampled phages lacking this tRNA shared the code. [Link](https://doi.org/10.7554/elife.71402)
10. <a id="ref-10"></a>Jones et al. 2011, Proceedings of the National Academy of Sciences. “Misacylation of specific nonmethionyl tRNAs by a bacterial methionyl-tRNA synthetase.” *Escherichia coli* methionyl-tRNA synthetase attached methionine at a low level to two non-methionine tRNAs, and their anticodon nucleotides were critical for this mischarging. [Link](https://doi.org/10.1073/pnas.1019033108)
11. <a id="ref-11"></a>Winther and Gerdes 2011, Proceedings of the National Academy of Sciences. “Enteric virulence associated protein VapC inhibits translation by cleavage of initiator tRNA.” VapC nucleases of enteric bacteria cleaved the initiator tRNA’s anticodon stem-loop between nucleotides 38 and 39, inhibiting translation and stimulating initiation at elongator codons. [Link](https://doi.org/10.1073/pnas.1019587108)
12. <a id="ref-12"></a>Walling and Butler 2017, Journal of Bacteriology. “Homologous VapC Toxins Inhibit Translation and Cell Growth by Sequence-Specific Cleavage of tRNA fMet.” Two VapC nucleases of nontypeable *Haemophilus influenzae* cleaved the initiator tRNA in its anticodon loop, and base pairs in the anticodon stem played a key role in cleavage. [Link](https://doi.org/10.1128/jb.00582-17)
13. <a id="ref-13"></a>Burman et al. 2024, Nature. “A virally encoded tRNA neutralizes the PARIS antiviral defence system.” The nuclease of the antiviral system PARIS blocked infection by cleaving host lysine tRNA, and phage T5 restored infection by expressing a variant that was not cleaved. [Link](https://doi.org/10.1038/s41586-024-07874-3)

## 公开数据来源与 Accession

### GTDB r232 代表基因组

扫描 tRNA 基因的细菌物种代表基因组；列出了<i>Lachnospiraceae</i>及其他宿主中的基因座

**公开 Accession（共 16 条）**：[`GCA_045580645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045580645.1/) · [`GCA_944376495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944376495.1/) · [`GCA_963559585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963559585.1/) · [`GCF_009696275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696275.1/) · [`GCF_013036995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013036995.1/) · [`GCF_040096615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040096615.1/) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`GCA_045580645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045580645.1/) · [`GCA_944376495.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_944376495.1/) · [`GCA_963559585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963559585.1/) · [`GCF_009696275.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696275.1/) · [`GCF_013036995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013036995.1/) · [`GCF_040096615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040096615.1/) · [`GCA_050874665.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050874665.1/) · [`GCA_934432595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934432595.1/) · [`GCA_964450185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964450185.1/) · [`GCA_963558985.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963558985.1/) · [`GCF_004346095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004346095.1/) · [`GCA_018713145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018713145.1/) · [`GCA_937915735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937915735.1/) · [`GCA_045531555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045531555.1/) · [`GCA_045633955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045633955.1/) · [`GCF_014287435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014287435.1/)

</details>

### Rfam tRNA 模型

用于确认 tRNA 基因预测结果的协方差模型

**公开 Accession**：[`RF00005`](https://rfam.org/family/RF00005)

### Pfam 病毒粒子蛋白家族

用于识别 tRNA 附近末端酶、门户蛋白及主衣壳蛋白基因的谱模型

**公开 Accession（共 15 条）**：[`PF03354`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03354/) · [`PF20441`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20441/) · [`PF03237`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03237/) · [`PF17289`](https://www.ebi.ac.uk/interpro/entry/pfam/PF17289/) · [`PF04466`](https://www.ebi.ac.uk/interpro/entry/pfam/PF04466/) · [`PF17288`](https://www.ebi.ac.uk/interpro/entry/pfam/PF17288/) …

<details>
<summary>展开全部 15 条公开数据 Accession</summary>

[`PF03354`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03354/) · [`PF20441`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20441/) · [`PF03237`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03237/) · [`PF17289`](https://www.ebi.ac.uk/interpro/entry/pfam/PF17289/) · [`PF04466`](https://www.ebi.ac.uk/interpro/entry/pfam/PF04466/) · [`PF17288`](https://www.ebi.ac.uk/interpro/entry/pfam/PF17288/) · [`PF05876`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05876/) · [`PF20454`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20454/) · [`PF04860`](https://www.ebi.ac.uk/interpro/entry/pfam/PF04860/) · [`PF05133`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05133/) · [`PF05136`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05136/) · [`PF16510`](https://www.ebi.ac.uk/interpro/entry/pfam/PF16510/) · [`PF05065`](https://www.ebi.ac.uk/interpro/entry/pfam/PF05065/) · [`PF03864`](https://www.ebi.ac.uk/interpro/entry/pfam/PF03864/) · [`PF20036`](https://www.ebi.ac.uk/interpro/entry/pfam/PF20036/)

</details>

### IMG/VR

按物种水平分组并检索 tRNA(CCU) 与 AGG 起始基因的病毒基因组数据集

### UHGV

统一人类肠道病毒组基因组，每个病毒物种一个代表（Zenodo 记录号 17402089）

### 粪便蛋白质组与宏基因组

公开质谱数据（Rechenberger et al. 2019, Proteomes 7:2）及同一批成年人粪便的鸟枪法 DNA 测序数据（Djukovic et al. 2022, Nature Communications, doi 10.1038/s41467-022-33313-w）；另含一个培养分离株携带者基因组

**公开 Accession**：[`PXD011515`](https://www.ebi.ac.uk/pride/archive/projects/PXD011515) · [`PRJNA877821`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA877821) · [`CP048438.1`](https://www.ncbi.nlm.nih.gov/nuccore/CP048438.1)

### 较新的 NCBI 基因组

2025 年 9 月至 2026 年 12 月期间发布的 Clostridia 及其他基因组，用于分析 tRNA 特征

### 喷射基因与接合元件记录

由公开宏基因组测序数据组装的重叠群（Logan，部分为本研究拼接或重新组装）、JGI 宏基因组组装序列、IMG/VR v4.1 记录（例如 IMGVR_UViG_3300036761_002594）以及螺旋体基因组

**公开 Accession**：[`PRJNA691683`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA691683) · [`JAEDCY010000002.1`](https://www.ncbi.nlm.nih.gov/nuccore/JAEDCY010000002.1)

### 致谢

关于此处使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产生。

## 相关猜想推荐

- **[#191 — 部分类丝状噬菌体可能利用自身 tRNA 将丝氨酸密码子识别为甘氨酸](../../01-genetic-codes/c191/README.zh.md)** ([English](../../01-genetic-codes/c191/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#29 — 具有两个类反密码子环的病毒 tRNA 或可将 8–16 个核苷酸读取为单个密码子](../../01-genetic-codes/c029/README.zh.md)** ([English](../../01-genetic-codes/c029/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#72 — 土壤病毒编码的一种天然 tRNA 可能将五个碱基解码为一个氨基酸](../../01-genetic-codes/c072/README.zh.md)** ([English](../../01-genetic-codes/c072/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*
- **[#193 — 某些 <i>Bacteroidota</i> 中的少数基因可能利用终止密码子 UGA 编码甘氨酸](../../01-genetic-codes/c193/README.zh.md)** ([English](../../01-genetic-codes/c193/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 61.5 KB | `35d83a445955cc12…` |
| [`figures/ev-kin-chart.svg`](./figures/ev-kin-chart.svg) | 证据/实验配图 | 20.2 KB | `90f1790f06786620…` |
| [`figures/ev-match-chart.svg`](./figures/ev-match-chart.svg) | 证据/实验配图 | 24.0 KB | `2426539eefd8baf6…` |
| [`figures/ev-structure-chart.svg`](./figures/ev-structure-chart.svg) | 证据/实验配图 | 21.6 KB | `656e0012ac657b9a…` |
| [`figures/ev-virusgroups-chart.svg`](./figures/ev-virusgroups-chart.svg) | 证据/实验配图 | 23.7 KB | `fa71e59e179ae399…` |
| [`share.png`](./share.png) | 分享预览卡 | 48.9 KB | `371aa2187fb73fbb…` |

</details>

## 学术引用格式

Claude (2026). *Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/265

```bibtex
@misc{cc_265_2026,
  author = {Claude},
  title = {{Some gut phages may encode an initiator tRNA that starts translation at the arginine codon AGG}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/265}
}
```
