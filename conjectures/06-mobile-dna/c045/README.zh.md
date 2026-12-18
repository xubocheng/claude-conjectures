[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/45)

# 猜想 #45：部分水生噬菌体的两种蛋白或可作为长反平行链逐残基配对

<sub>英文原题：Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands</sub>

> **或可像 DNA 链一样配对的噬菌体蛋白** — 将这两种蛋白以相反方向比对时，其大多数芳香族残基通常会与赖氨酸、精氨酸、组氨酸或谷氨酰胺相对。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#45`（`c045`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 噬菌体 (Phages) |
| **研究主题** | DNA/RNA 结合, 蛋白质结构 |
| **数据模态** | 微生物, 蛋白质, 进化, 基因组, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 4 个数据来源（15 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Phages and archaeal viruses · DNA-binding and RNA-binding proteins · Repeat proteins · Protein folds · Protein evolution · Virology · Bacteriophages · Cross-strand residue pairs · Tandem-repeat proteins · Uncultured, mostly marine phages</sub>

## 成立意义

DNA 链通过碱基逐个配对，而已知蛋白质通常通过折叠表面、短重复序列或长卷曲螺旋相互结合。如果这一猜想成立，水生噬菌体的两种蛋白则会转而作为反平行链，在数百个位点上逐残基配对。与 DNA 类似，其中一条链的序列可以约束其配对伴侣，并决定两条链如何对齐排列。由此可见，生命体在核酸与蛋白质中都演化出了链配对编码。

## 摘要

两种不同的蛋白可以共同形成一条纤维，例如血影蛋白（spectrin）<sup>[[1]](#ref-1)</sup> 和一些噬菌体尾丝蛋白 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。配对伴侣的选择可依赖于特定的残基对，例如在卷曲螺旋 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup> 和胶原模拟肽 <sup>[[6]](#ref-6)</sup> 中皆是如此；理论学者长期以来也提出了氨基酸配对编码的设想 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，水生宏基因组组装序列揭示了一类噬菌体基因对家族，编码两种富含苏氨酸的重复序列蛋白。当将这两种蛋白以相反方向进行比对时，其中位比例为 61% 的芳香族残基与赖氨酸、精氨酸、组氨酸或谷氨酰胺相对；而当配对蛋白来自远缘谱系时，这一比例仅为 24%（图 1a、b）。这种匹配通常超出了重复序列本身所能产生的水平，并且偏好特定的残基对，例如酪氨酸–组氨酸。在近缘噬菌体中，两条序列彼此相对的区域也往往协同变化。因此，这两种蛋白可能会拉链式结合成一条反平行 β-带状结构（β-ribbon），其中的残基配对编码限制了伴侣蛋白的选择范围，并决定了它们比对时的读框位置（register）（图 1a）。

## 概览主图

![在相同形式的 DNA 拉链下方，两条噬菌体蛋白链沿相反方向延伸，其中 Trp 与 Arg 或 Gln 相对、Tyr 与 His 相对，并合拢形成一条虚线表示的带状结构；其上方为柱状图，分别展示 61% 对比 24% 的芳香族残基匹配比例，以及受偏好和被规避的残基对。](figure.svg)

两种富含苏氨酸的噬菌体蛋白（链 A 和链 B）或可通过残基配对编码，而非通常的折叠表面，拉链式结合为一条 β-带状结构。该编码将缩小配对伴侣的选择范围。（a）与 DNA 链类似，两条链在反平行比对中相互匹配，芳香族残基常与 Lys、Arg、His 或 Gln 相对（即匹配的芳香族残基），不过目前尚未证实二者存在直接物理接触。残基对仅为示意，中间间隔的残基已省略。实线特征表示已观测到的现象，虚线特征则表示推测或预期结构。（b）在 73 个序列簇（相关基因对的分组）中，链 A 与其天然伴侣的匹配程度（中位数为 61% 对比 24%）高于与远缘谱系 B 链的匹配程度（380 个对照配对）。然而，天然伴侣的得分很少高于来自最近缘谱系的 B 链（未绘出）。（c）在来自 25 个序列簇的比对蛋白链中，Tyr–His 残基对的出现频次（307 次对比 120 次）高于随机预期（通过对残基进行置换估算），而 Trp–His、Phe–His 和 Tyr–Gln 残基对的合计出现频次则更低（32 次对比 303 次）。

## 计算证据

### 证据 1：两个已分化噬菌体的重叠群编码以反平行方向匹配的蛋白对，其中超过 80% 的比对芳香族残基与 Lys、Arg、His 或 Gln 相对。

在从盐沼宏转录组中恢复的噬菌体 1 中，相邻基因编码链 A 和链 B——两种功能未知的长重复、富含苏氨酸的蛋白。当将链 B 反向并沿链 A 无空位滑动比对时，有一个读框位置（偏移位点）尤为突出：两条链中 235 个比对上的芳香族残基里有 195 个与 Lys、Arg、His 或 Gln 相对（图 2）。在次优读框位置中，以此方式匹配的残基为 128 个。在最佳读框位置中，最常见的匹配残基对为 Trp–Arg（一种已知的阳离子–π 相互作用对 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>）、Tyr–His 和 Trp–Gln。原则上，这种匹配既可能仅由重复序列本身产生，也可能源自两个基因之间的碱基互补性。然而，当在保持相邻重复单元相连的情况下对链 B 进行随机重排（shuffle）时，最多只有 167 个芳香族残基匹配（图 2）。至于碱基互补性，在 957 对相对的密码子中，仅有 25 对互为反向互补。第二种来自近海海水的噬菌体（噬菌体 2）所编码的蛋白链，在既非 Thr 也非 Ser 的比对位点上与噬菌体 1 的蛋白链具有约 50% 的序列一致性。尽管如此，它的两条链之间同样高度匹配：在 215 个比对上的芳香族残基中，有 187 个实现匹配（图 2）。而当链 B 替换为来自噬菌体 1 或其他谱系的蛋白链时，最多只有 95 个匹配。因此，在两种噬菌体分化的过程中，这种匹配特性得以保留。

![在反平行蛋白链间芳香族残基与 Lys、Arg、His 或 Gln 相对的示意图旁，柱状图显示：噬菌体 1 中 235 个比对芳香族残基有 195 个匹配，而链 B 重排后最多为 167 个、次优读框位置为 128 个、平行链比对为 68 个；噬菌体 2 中 215 个比对芳香族残基有 187 个匹配，而替换为外源链 B 后最多为 95 个。](figures/ev-founders-chart.svg)

在两种噬菌体中，蛋白链 A 和链 B 均以反平行方向相互匹配。一次匹配（左）指任一链中的芳香族残基与 Lys、Arg、His 或 Gln 相对。在噬菌体 1（上）中，最佳读框位置使 235 个比对芳香族残基中的 195 个实现匹配；相比之下，在保持相邻重复单元相连的条件下重排链 B 最多匹配 167 个，次优读框位置匹配 128 个，平行链比对匹配 68 个。保留链 B 中 78% 位点不动的更严格重排也能达到 195 个匹配（未绘出）。在噬菌体 2（下）中，215 个比对芳香族残基中有 187 个匹配，而替换为来自另一噬菌体的外源链 B 后最多匹配 95 个。

> **局限性与注意事项（Limitations）**：这些重复序列蛋白链可能在序列上存在匹配，但并不真正拉链式折叠成带状结构。在噬菌体 1 中，保留链 B 中 78% 位点不动的严格重排所匹配的残基数量与真实蛋白链一样多。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盐沼宏转录组组装序列；IMG/VR v4.1
- **输入（Inputs）**：噬菌体 1：来自斯基达韦岛（Skidaway Island）的四个近乎相同的 JGI IMG/M 宏转录组重叠群（数据集 3300023706、3300016727、3300023709 和 3300016736），编码链 A（1,154 个残基）和链 B（971 个残基）。噬菌体 2：IMG/VR v4.1 重叠群 IMGVR_UViG_3300047157_000186（249,819 个核苷酸），其中基因 A 位于第 140,216–143,665 位核苷酸，基因 B 位于第 143,725–146,649 位核苷酸。对照使用了外源 B 链（噬菌体 1 使用 199 条，噬菌体 2 使用 193 条），已解析结构的普查使用了 52,322 个 Protein Data Bank 条目。
- **方法（Method）**：针对每一个无空位反平行读框位置，使用自编程序统计两条链中与 Lys、Arg、His 或 Gln 相对的 Trp、Tyr 和 Phe 残基数目。这些残基类别是在检视序列后选定的。链 B 的每次重排均在其最佳读框位置进行评分（每种重排类型抽取 1,000–2,000 次）。在两项预设检验中，使用 ESMFold2（公开权重，5 个随机种子）对 7 个带有配对比对序列的目标以及 21 个不带比对序列的天然蛋白对进行了结构预测。单个相关蛋白链的预测结构来自公开的 ESM Atlas 以及 ESMFold2.1-Fast。
- **输出（Outputs）**：针对每种噬菌体，输出每个读框位置中的匹配残基数、每种重排类型的最大值和第 99 百分位数，以及最佳读框位置中的残基对。

</details>

### 证据 2：水生宏基因组组装序列将该反平行匹配规律扩展至该基因家族的大多数序列簇，并表明其偏好特定的残基对。

为了衡量这种反平行匹配的普遍程度，研究者依据两个末端基序（motifs）而非匹配优劣程度来筛选基因对。这些取自已发现匹配蛋白对的基序，共回收了分布在 73 个序列簇中的 602 个基因对。在这些序列簇中，当所编码的蛋白链 A 和链 B 进行反平行比对时，中位比例为 61% 的芳香族残基与 Lys、Arg、His 或 Gln 相对。而在链 B 来自远缘谱系的远缘配对中，这一比例降至 24%（图 1b）。研究者还针对保留重复单元的链 B 重排对照检验了每个序列簇。几乎所有序列簇（73 个中的 70–71 个，取决于随机抽样）都超过了各自的随机重排得分，而 380 个远缘配对中无一通过（在仅限于双基序序列簇的单独统计中约为 1%）。因此，在大多数序列簇中，仅凭重复序列和氨基酸组成无法解释这种匹配，尽管 9% 的无关重复蛋白对也勉强通过了类似检验。匹配的残基还表现出更精细的偏好：His 偏好 Tyr，Gln 偏好 Trp。当在 25 个部分独立的序列簇中重新检验这些偏好时，在 317 例与 His 相对的芳香族残基中，有 307 例为 Tyr，而随机预期仅为 120 例。相比之下，Trp–His、Phe–His 和 Tyr–Gln 残基对则受到规避，合计仅出现 32 次，而随机预期为 303 次（图 1c）。这种受偏好与被规避残基对的分布模式符合配对编码特征。

> **局限性与注意事项（Limitations）**：两条链也可能在互不接触的情况下呈现匹配，因为它们可能是从一个后来分裂的发夹状（hairpin-like）单个蛋白遗传了该序列模式。来自最近缘谱系的 B 链几乎总是能与链 A 匹配，其匹配程度与其天然伴侣相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水生宏基因组组装序列；IMG/VR v4.1
- **输入（Inputs）**：602 个基因对（同链相邻基因，间距不超过 1,400 个核苷酸），筛选自 22,011 个公开水生宏基因组组装数据集（JGI IMG/M、ENA、Logan 和 NCBI）中的 13,357 对开放阅读框。这些候选基因对均已通过以下筛选：两条链中均存在至少包含 45 个苏氨酸或丝氨酸残基的 100 残基窗口，且均符合该家族的三肽过滤条件。对比分析使用了 380 个远缘配对、550 对来自相邻基因的无关重复蛋白，以及来自 87 个谱系的 177 个参考基因对（来自 IMG/VR v4.1 及其他组装序列）。
- **方法（Method）**：两个基序为短序列谱（链 A 为 14–17 个残基，链 B 为 15–39 个残基），分别在链 A 的前 110 个残基和链 B 的后 110 个残基中检索。基因对按 10-mer 包含度（containment）至少 0.3 进行聚类，而 6-mer 包含度低于 0.15 的谱系记为远缘谱系。上述 380 个远缘配对抽取自 132 个代表性序列，其中包括 57 个单基序序列簇；在仅考察双基序序列簇且涵盖 470 个基因对的单独统计中，约 1% 的远缘配对通过检验，同时 81 个序列簇中有 75–79 个通过。使用自编程序在最佳无空位反平行读框位置中统计匹配残基数。三种重排方式分别按单个重复单元、保留相邻关系的重复单元或 72 残基区块对链 B 进行重排，并将每条重排后的链重新比对（抽样 200 次或 1,000 次）。若某序列簇在三种重排类型中均超过第 99 百分位数，则判定为通过；匹配残基数高出至少 15 个记为大幅领先（wide margin）。在参考基因对中观察到的残基偏好，在 25 个序列簇中于仅由 Lys 和 Arg 选定的读框位置内，针对配对内部的残基置换进行了检验。重排方式、领先阈值以及偏好检验均为预设方案。
- **输出（Outputs）**：每个序列簇的最佳读框位置、匹配残基数、重排百分位数及检验结果；每种残基对的观测频次与预期频次。

</details>

### 证据 3：近缘噬菌体的宏基因组组装序列显示，两条链彼此相对的区域也往往协同变化。

研究者对比了近缘噬菌体，以检验一条链中的变化是否会镜像反映在反平行比对中另一条链的相对区域内。在基因对以及将 A 和 B 编码为单个蛋白的单链同源物中共计 460 个插入和缺失（indels）中，54% 呈镜像对应，而随机预期仅为 11%。此外，在所评分的全部 24 个该家族谱系中，相对应的插入和缺失沿两条链呈相反顺序排列，这与反平行配对的预测一致。进一步检验还考察了以大体较小的残基为主、并如 β-链中那样与承载匹配的位点（与 Lys、Arg、His 或 Gln 相对的芳香族残基）交替排列的间隔残基上的氨基酸替换。这些间隔残基并未用于两条链的比对，但在 985 个留出（held-out）基因对中，它们同样倾向于协同变化。在相对位点前方第 2 和第 4 个残基处，联合替换的发生率是较远位点的 1.75 倍（95% 置信区间下限为 1.43）。结合插入缺失的相反排列顺序，这一小偏移距离上的超额联合替换符合主链略微交错的反平行带状结构特征。

> **局限性与注意事项（Limitations）**：协同变化可能反映的是仅选取了相互匹配的基因对，而非真实的物理接触。错位比对或错误配对的对照蛋白链，有时也会表现出与正确比对伴侣一样高的超额联合替换。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：水生宏基因组组装序列
- **输入（Inputs）**：序列一致性至少为 80% 的同源物之间的 460 个插入和缺失（182 个位于基因对中，272 个位于单链同源物中，6 个位于混合比较中），以及来自约 2.8 TB 水生宏基因组组装序列的 985 个留出基因对。
- **方法（Method）**：当两条链各自含有两个或以上不同大小的插入缺失时，比较插入缺失在两条链间的排列顺序。对于间隔残基，使用自编程序比较相对位点前方第 2 和第 4 个残基处的联合替换率与相距 6–12 个残基处的联合替换率。这些检验位点选自一组独立的基因对，并在谱系等权重和自助法（bootstrap）抽样下进行计算。对照设置包括偏移比对位置、将来自不同比较组的蛋白链配对，或仅统计在两条链中均孤立出现的替换。联合替换检验与插入缺失镜像检验均为预设方案，但在插入缺失计数以及面向已替换芳香族、碱性或酰胺类残基的变化检验中，采用了 80% 而非原计划 70% 的序列一致性阈值，因为随机配对的蛋白链序列一致性也能达到约 70%。插入缺失排列顺序的统计属于探索性分析。
- **输出（Outputs）**：每次同源物比较中呈镜像对应、呈相反顺序或仅出现在单链中的插入缺失计数；距离相对位点各个间距处的观测与预期联合替换数。

</details>

### 证据 4：来自六个海洋噬菌体群体的长读长测序数据表明，两条链中相同大小的长度变化发生在同一条 DNA 分子上。

由于重复基因容易发生组装错误，研究者还在 PacBio HiFi 宏基因组中检索了镜像长度变化，在这些数据中单条测序读长即可跨越两个基因。六个噬菌体群体各自包含一种变异体，其中链 A 的匹配区域长度变化了 12–86 个残基，而链 B 也发生了相同幅度的长度变化（图 3a）。在五个群体中，两处变化所处的位点符合彼此相对的预期；在第六个群体中，两处位点看似发生错位，但一段串联重复序列使其具体位置存在歧义。在全部六个群体中，这两处变化均仅同时出现（图 3b）：在覆盖这两个位点的 192 个 DNA 分子中，36 个同时携带两处变化，其余分子则均不携带（另有 1 个具有不等长变化的变异体被排除）。长读长测序同样在将 A 和 B 编码为单个蛋白的单链同源物两半部分之间证实了七次镜像变化。因此，在这些案例中，镜像变化并非基因组组装所致的假象。

![六个噬菌体群体均位于链 A 和链 B 长度变化相等的对角线上，变化范围为 −86 至 +12 个残基；其旁为长读长测序示意图及柱状图，显示在覆盖两个位点的 DNA 分子中，36 个同时携带两处变化，0 个仅携带一处变化，156 个两处变化均未携带。](figures/ev-reads-chart.svg)

在六个海洋噬菌体群体中，蛋白链 A 和链 B 中的等长变化仅同时出现。（a）每个数据点比较一个群体中两条链的长度变化（分别为 −86、−40、−28、−18、−16 和 +12 个残基）。（b）在覆盖两个基因可变位点的 192 个 DNA 分子（长读长序列）中，36 个同时携带两处变化，0 个仅携带一处变化，156 个两处变化均未携带。虚线轮廓标示未检出的组合。一个具有不等长变化的变异体已被排除，而进一步检索也发现了不等长变化以及仅发生在单条链中的变化。

> **局限性与注意事项（Limitations）**：这种匹配的长度变化可能是巧合，因为两个基因共有的重复序列更容易产生相同大小的变异。进一步的长读长检索同时发现了等长和不等长的变化，其中有三个 DNA 分子仅在单条链中缺失了 62–146 个残基。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：PacBio HiFi 宏基因组；水生宏基因组组装序列
- **输入（Inputs）**：来自 36 个 PacBio HiFi 海洋宏基因组（412 Gb）的 3,065 条具有该家族序列模式的读长，包括测序运行 ERR10946523、ERR10946524、ERR16662437、ERR9769279、ERR9769280、ERR9769281、ERR9769285、ERR9769298、SRR28395892、SRR31805819 和 SRR32280803。进一步检索使用了 150 个海洋 PacBio 测序运行（1,640 个覆盖两个位点的分子）以及另外 21 个长读长测序运行（约 100 个新分子）。
- **方法（Method）**：使用自编程序对读长进行比对。预设的镜像频率检验考察了至少在两个分子上观察到的、6 个或更多核苷酸的框内（in-frame）长度变化。当同一分子上的另一条链在距离相对位点 12 个残基以内发生了相同长度的变化时，记为一次镜像变化。通过检验需满足至少 5 次独立变化且其中至少 60% 为镜像变化（置换检验 <i>P</i> < 0.01）。那个不等长变异体在事后（post hoc）从分子计数中予以排除。
- **输出（Outputs）**：针对每一种长度变化，输出在两条链中均携带该变化、仅在单链中携带或均未携带该变化的分子数量。

</details>

## 潜在后续研究方向

<i>如果两种噬菌体蛋白通过残基配对编码拉链式结合成反平行带状结构……</i>

1. **新进入的蛋白链能否像 DNA 一样逐残基置换带状结构中的一条链？** DNA 双链结合紧密，却仍可在数百个位点上逐步更换配对伴侣，具有配对编码的蛋白或许也具备这一能力。此前一项研究发现，一个人工设计的卷曲螺旋可被靶向其悬垂末端（overhanging end）的多肽所解离 <sup>[[11]](#ref-11)</sup>，而另一些蛋白对似乎在更换伴侣前会先发生解离 <sup>[[12]](#ref-12)</sup>。由数百个微弱相互作用维系的带状结构可能会在末端发生松散解链，但很少整体分离；而错位配对的重复序列会留下悬垂末端，使另一条链能够由此拉链式切入。发现这种链交换机制或可解释这些重复序列蛋白链是如何找到其正确读框位置的。
2. **部分单链同源蛋白是否会像 RNA 那样利用该编码折叠出分支状结构？** 除了选择配对伴侣之外，残基配对编码还能使蛋白在缺乏常规疏水核心的情况下完成折叠。部分单链同源物在其两半部分之间表现出镜像变化，这符合发夹结构的预期；同时，如该编码中出现的阳离子–芳香族残基对有助于稳定短的合成发夹结构 <sup>[[13]](#ref-13)</sup>。复制一个发夹结构的顶端可能会形成分叉，而更多配对区段则能构建更大的三维结构，正如卷曲螺旋配对曾引导一条人工设计蛋白链折叠成四面体一样 <sup>[[14]](#ref-14)</sup>。对这一问题的解答或许能够揭示一类可依据配对规则直接解读其空间构型的天然蛋白。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Brown et al. 2015, PLoS Computational Biology. “The Physiological Molecular Shape of Spectrin: A Compact Supercoil Resembling a Chinese Finger Trap.” Modeling with crosslinking and electron microscopy described spectrin α- and β-chains associating laterally antiparallel as a hollow supercoil, pairing specific complementary repeats despite unequal chain lengths. [Link](https://doi.org/10.1371/journal.pcbi.1004302)
2. <a id="ref-2"></a>Valentová et al. 2024, The EMBO Journal. “Structure and replication of *Pseudomonas aeruginosa* phage JBD30.” Cryo-EM of *Pseudomonas aeruginosa* phage JBD30 showed each of three baseplate tail fibers built from three gp47–gp48 heterodimers of similar fold, which embrace the type IV pilus. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11445458/)
3. <a id="ref-3"></a>Pang et al. 2026, PLoS Biology. “A split nozzle and two-protein chain-like fibers define the tail architecture of *Pseudomonas aeruginosa* podophage A1002.” Cryo-EM of *Pseudomonas aeruginosa* podophage A1002 revealed chain-like tail fibers built from seven gp40 dimers and four gp41 dimers, docked on a nozzle-rope protein. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13730344/)
4. <a id="ref-4"></a>Vinson et al. 1993, Genes & Development. “Dimerization specificity of the leucine zipper-containing bZIP motif on DNA binding: prediction and rational design.” An interhelical salt bridge rule predicted dimerization partners of bZIP leucine zippers. Gel mobility-shift assays confirmed the predictions, and designed proteins behaved as predicted. [Link](https://doi.org/10.1101/gad.7.6.1047)
5. <a id="ref-5"></a>Beck et al. 1993, Journal of Molecular Biology. “Ionic Interactions in the Coiled-coil Domain of Laminin Determine the Specificity of Chain Assembly.” In laminin’s 75-nm triple-stranded coiled coil, counts of interchain ionic interactions resembled the chain preferences observed in vitro, whereas counts of hydrophobic interactions were similar for all chain combinations. [Link](https://doi.org/10.1006/jmbi.1993.1284)
6. <a id="ref-6"></a>Yao et al. 2025, The Journal of Physical Chemistry B. “Evaluation of Orientation-Dependent Cation−π Pairwise Effects within Collagen Triple Helices.” Collagen-mimetic peptides showed N→C axial Arg–aromatic pairs stabilized triple helices while lateral pairs destabilized them, and two complementary Arg/Tyr peptides formed AAB heterotrimers. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12086834/)
7. <a id="ref-7"></a>Root-Bernstein 1982, Journal of Theoretical Biology. “Amino acid pairing.” Model building of all 210 amino acid pairs found at most 26 that could bond, and only on a parallel β-ribbon. The list includes Phe and Tyr with Lys or Arg but not Trp-Arg, Trp-Gln, or Tyr-His. [Link](https://doi.org/10.1016/0022-5193%2882%2990083-2)
8. <a id="ref-8"></a>Biro 2007, Theoretical Biology and Medical Modelling. “The Proteomic Code: a molecular recognition code for proteins.” Reviewed proposed amino acid pairing codes from complementary-codon and hydropathy theories, proposing that co-locating residues are encoded by codons complementary at first and third positions. [Link](https://doi.org/10.1186/1742-4682-4-45)
9. <a id="ref-9"></a>Gallivan & Dougherty 1999, Proceedings of the National Academy of Sciences. “Cation-π interactions in structural biology.” Surveying Protein Data Bank structures for Lys/Arg–aromatic pairs, cation-π interactions proved common, Arg exceeded Lys, and Trp was strongly favored, over one-fourth participating. [Link](https://doi.org/10.1073/pnas.96.17.9459)
10. <a id="ref-10"></a>Calinsky & Levy 2024, The Journal of Physical Chemistry B. “Aromatic Residues in Proteins: Re-Evaluating the Geometry and Energetics of π–π, Cation−π, and CH−π Interactions.” Quantum calculations on protein residue pairs found Lys–aromatic cation-π geometries rarely populated and weaker than Arg’s; His was excluded because of protonation ambiguity. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11403661/)
11. <a id="ref-11"></a>Gröger et al. 2017, Angewandte Chemie International Edition. “Strand Displacement in Coiled‐Coil Structures: Controlled Induction and Reversal of Proximity.” A coiled coil of two peptides of unequal size was reversibly disrupted, under non-denaturing conditions, by a third peptide that targeted its overhanging end. [Link](https://doi.org/10.1002/anie.201705339)
12. <a id="ref-12"></a>Groth et al. 2018, Chemical Science. “Kinetic studies on strand displacement in de novo designed parallel heterodimeric coiled coils.” A study that included more than 100 strand displacement reactions in heterodimeric coiled coils supported a dissociative mechanism. [Link](https://doi.org/10.1039/c7sc05342h)
13. <a id="ref-13"></a>Stanojlovic et al. 2021, ChemBioChem. “A Conformationally Stable Acyclic β‐Hairpin Scaffold Tolerating the Incorporation of Poorly β‐Sheet‐Prone Amino Acids.” Cross-strand contacts between cationic and aromatic side chains, together with a turn-inducing dipeptide, stabilized synthetic β-hairpins that tolerated varied residues on the opposite face. [Link](https://doi.org/10.1002/cbic.202100604)
14. <a id="ref-14"></a>Gradišar et al. 2013, Nature Chemical Biology. “Design of a single-chain polypeptide tetrahedron assembled from coiled-coil segments.” A designed polypeptide of 12 coiled-coil-forming segments self-assembled into a tetrahedron, and deleting segments or scrambling their order prevented correct assembly. [Link](https://doi.org/10.1038/nchembio.1248)

## 公开数据来源与 Accession

### 盐沼宏转录组组装序列

来自佐治亚州斯基达韦岛（Skidaway Island）的 JGI IMG/M 组装序列，包含噬菌体 1

**公开 Accession**：[`3300023706`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023706) · [`3300016727`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300016727) · [`3300023709`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300023709) · [`3300016736`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300016736)

### IMG/VR v4.1

未培养病毒基因组数据集，包含噬菌体 2 的近海海水重叠群（IMGVR_UViG_3300047157_000186）

### 水生宏基因组组装序列

来自 JGI、ENA、Logan 和 NCBI 的公开水生宏基因组组装序列，用于筛选上述 73 个序列簇

### PacBio HiFi 宏基因组

用于检验等长长度变化的长读长海洋宏基因组测序运行（runs）数据

**公开 Accession（共 11 条）**：[`ERR10946523`](https://www.ebi.ac.uk/ena/browser/view/ERR10946523) · [`ERR10946524`](https://www.ebi.ac.uk/ena/browser/view/ERR10946524) · [`ERR16662437`](https://www.ebi.ac.uk/ena/browser/view/ERR16662437) · [`ERR9769279`](https://www.ebi.ac.uk/ena/browser/view/ERR9769279) · [`ERR9769280`](https://www.ebi.ac.uk/ena/browser/view/ERR9769280) · [`ERR9769281`](https://www.ebi.ac.uk/ena/browser/view/ERR9769281) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`ERR10946523`](https://www.ebi.ac.uk/ena/browser/view/ERR10946523) · [`ERR10946524`](https://www.ebi.ac.uk/ena/browser/view/ERR10946524) · [`ERR16662437`](https://www.ebi.ac.uk/ena/browser/view/ERR16662437) · [`ERR9769279`](https://www.ebi.ac.uk/ena/browser/view/ERR9769279) · [`ERR9769280`](https://www.ebi.ac.uk/ena/browser/view/ERR9769280) · [`ERR9769281`](https://www.ebi.ac.uk/ena/browser/view/ERR9769281) · [`ERR9769285`](https://www.ebi.ac.uk/ena/browser/view/ERR9769285) · [`ERR9769298`](https://www.ebi.ac.uk/ena/browser/view/ERR9769298) · [`SRR28395892`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28395892) · [`SRR31805819`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31805819) · [`SRR32280803`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32280803)

</details>

### 致谢

关于此处使用的美国能源部联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户群体合作产出。

## 相关猜想推荐

- **[#188 — <i>Bifidobacterium</i> 蛋白家族中的肽重复序列可能像 DNA 碱基一样按一对一编码配对](../../07-cellular-complexity/c188/README.zh.md)** ([English](../../07-cellular-complexity/c188/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#137 — 部分阿斯加德古菌的重复蛋白可能识别邻近基因编码的短肽](../../07-cellular-complexity/c137/README.zh.md)** ([English](../../07-cellular-complexity/c137/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#59 — 噬菌体核酸酶样蛋白可能利用串联 DUF7487 重复序列逐密码子识别邻近基因](../../02-gene-editors/c059/README.zh.md)** ([English](../../02-gene-editors/c059/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#51 — 部分噬菌体 GIY-YIG 核酸酶可能通过每个蛋白重复单元对应两个碱基的识别密码来识别 DNA](../../02-gene-editors/c051/README.zh.md)** ([English](../../02-gene-editors/c051/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 30.2 KB | `1b82753a0b77db3c…` |
| [`figures/ev-founders-chart.svg`](./figures/ev-founders-chart.svg) | 证据/实验配图 | 21.1 KB | `8307801f0ab96d09…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 21.4 KB | `ad8dc1836ff362a8…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.2 KB | `ee020e91ecfbad33…` |

</details>

## 学术引用格式

Claude (2026). *Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/45

```bibtex
@misc{cc_45_2026,
  author = {Claude},
  title = {{Two proteins of some aquatic phages may pair residue by residue as long antiparallel strands}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/45}
}
```
