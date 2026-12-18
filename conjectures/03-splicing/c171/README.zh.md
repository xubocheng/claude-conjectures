[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/171)

# 猜想 #171：真菌病原体 <i>Beauveria</i> 的脱氨酶可能编辑受感染果蝇的脂肪体 mRNA

<sub>英文原题：A deaminase from the fungal pathogen *Beauveria* may edit fat-body mRNAs in infected fruit flies</sub>

> **真菌感染中的 RNA 编辑** — 在感染 <i>Beauveria</i>（白僵菌属）一天之内，果蝇脂肪体 mRNA 中即出现 C-to-U 变化，并在单个分子上成簇分布。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#171`（`c171`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v3`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真菌 (Fungi), 无脊椎动物 (Invertebrates) |
| **研究主题** | RNA 编辑, 免疫与防御, 细胞器与共生 |
| **数据模态** | 动物, 基因与 RNA, RNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（29 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：RNA editing and modification · Deaminases · Insects · Insect-fungus interactions · C-to-U changes · entomopathogenic fungi · Drosophila fat body</sub>

## 成立意义

动物细胞能够利用将胞嘧啶转化为尿嘧啶的脱氨酶来编辑自身的 mRNA。如果这一猜想成立，那么在感染真菌 <i>Beauveria</i>（白僵菌属）的果蝇体内，此类酶将来源于病原体，并会编辑脂肪体（控制免疫与代谢的器官）中的大量 mRNA。由于其中部分 mRNA 编码免疫调控因子，这些编辑可能会削弱果蝇的免疫防御能力。由此，病原体便能直接编辑其宿主的 mRNA。

## 摘要

脱氨酶可催化人类 mRNA 的 C-to-U 编辑<sup>[[1]](#ref-1)</sup>，已有研究提出某些细菌会将此类酶作用于宿主核酸<sup>[[2]](#ref-2)</sup>。宿主 RNA 也已被证实是病原体的靶标，例如 <i>Legionella</i>（军团菌属）会氧化 mRNA<sup>[[3]](#ref-3)</sup>，而 <i>Beauveria</i> 则会利用小 RNA 沉默蚊子的免疫基因<sup>[[4]](#ref-4)</sup>。对全果蝇 RNA-seq 数据的重新分析现已表明，在感染 <i>Beauveria</i> 后 24 小时内，果蝇的脂肪体及免疫相关 mRNA 便出现了 C-to-U 变化（图 1a）。在选定的脂肪体 mRNA 中，这些变化累及 0.5–1.3% 的胞嘧啶，并在单个分子上成簇发生（图 1b、c）。相比之下，在另一项针对另一种真菌 <i>Entomophthora muscae</i>（蝇虫霉）感染果蝇的独立研究中，尽管该组果蝇的感染负荷更高，此类变化仍维持在背景水平。因此，被预测可分泌脱氨酶的 <i>Beauveria</i> 可能会利用此类酶来编辑果蝇的脂肪体 mRNA，其中包括免疫调控因子的 mRNA（图 1a）。

## 概览主图

![人类细胞利用自身脱氨酶编辑其 mRNA，而真菌 Beauveria 感染果蝇后可能分泌一种脱氨酶（虚线绘出）进入脂肪体细胞，使其 mRNA 获得成簇的 C-to-U 变化并可能削弱免疫防御；下方柱状图显示这些变化出现在感染 Beauveria 的果蝇中，而未出现在未感染果蝇或感染负荷更高的 Entomophthora 果蝇中。](figure.svg)

<i>Beauveria</i> 脱氨酶可能编辑受感染果蝇的脂肪体 mRNA（包括免疫调控因子的 mRNA）。(a) 人类细胞利用自身脱氨酶编辑其 mRNA，而果蝇脂肪体细胞可能接收来自真菌分泌的该酶，从而可能削弱免疫防御。实线表示观测结果，虚线表示推测机制，碱基仅为示意。(b) 净 C-to-U 率定义为全果蝇 RNA-seq 中被读作 U 的胞嘧啶百分比减去 G-to-A 背景值。在选定的脂肪体 mRNA 中，感染 <i>Beauveria</i> 24 小时后的三组果蝇混合样本中该比率达到 0.51–1.33%。而在 <i>Entomophthora</i> 对照组（来自另一项独立研究、真菌 <i>E. muscae</i> 感染负荷更高的果蝇）中该比率至多为 0.003%，在未感染对照组中至多为 0.029%。(c) 编辑簇（定义为单个测序片段上至少包含 3 个 C-to-U 变化且其他变化至多为 2 个）出现在来自 <i>Beauveria</i> 感染果蝇的 3,925 个脂肪体 mRNA 片段中的 253 个（6.4%）上，而在来自 <i>Entomophthora</i> 对照组的 11,222 个片段中无一出现。

## 计算证据

### 证据 1：全果蝇 RNA-seq 显示在感染 <i>Beauveria</i> 24 小时后脂肪体及免疫 mRNA 中出现 C-to-U 变化，而在另一项独立研究中感染负荷更高的 <i>Entomophthora muscae</i> 后未出现该变化。

研究人员对公共批量（bulk）RNA-seq 数据计算了净 C-to-U 率，即扣除背景后被读作 U 的胞嘧啶百分比。在选定的脂肪体标志物 mRNA 中，感染 <i>Beauveria</i> 24 小时的三组果蝇混合样本池的该比率达到 0.51–1.33%，而未感染果蝇至多为 0.029%（图 2a）。对 3,000 个基因的普查表明，这些变化偏好脂肪体 mRNA，但并不局限于脂肪体。在同一批样本池中，主要在脂肪体中表达的基因的中位比率为 0.34–1.01%，而所有表达基因的总体中位比率为 0.10–0.29%。在第二项 <i>Beauveria</i> 研究中，<i>w1118</i> 品系果蝇在感染 72 小时后，大多数表达的 mRNA 均受到了影响。为检验这些变化是否只是严重真菌感染的普遍效应，研究团队在重新分析的 9 只活体 <i>E. muscae</i> 感染果蝇数据<sup>[[5]](#ref-5)</sup>中对相同标志物进行了评分。这 9 只果蝇的真菌负荷均高于 24 小时 <i>Beauveria</i> 样本池（图 2b），但其净 C-to-U 率仍接近于零（至多 0.003%；图 2a）。包含免疫调控因子 <i>Relish</i> 在内的另外 11 个 mRNA 的探索性集合也在两种真菌之间呈现出相同的对比。因此，尽管该比率往往随 <i>Beauveria</i> 的真菌负荷增加而上升，但这些数据不支持仅凭高负荷感染就能导致该现象。

![三个果蝇剪影旁的两个柱状图显示：三组 Beauveria 感染样本池的净 C-to-U 率为 0.51% 至 1.33%，而未感染果蝇至多为 0.029%，9 只 Entomophthora muscae 感染果蝇至多为 0.003%，尽管这 9 只果蝇均携带更高的真菌负荷。](figures/ev-fatbody-chart.svg)

全果蝇 RNA-seq 显示，在选定的脂肪体标志物 mRNA 中，<i>Beauveria</i> 感染后出现 C-to-U 变化，而在另一项独立研究中感染负荷更高的 <i>Entomophthora muscae</i> 后未出现该变化。(a) 净 C-to-U 率是被读作 U 的胞嘧啶百分比减去 G-to-A 背景值。从上到下，感染 <i>Beauveria</i> 24 小时后的三组果蝇样本池分别达到 0.83%、0.51% 和 1.33%。其余柱条给出未感染对照组以及 9 只活体 <i>E. muscae</i> 感染果蝇中的最高比率。(b) 同一批样本池每 1,000 条宿主读段中分别含有 1.25、1.54 和 2.70 条真菌读段，而 <i>E. muscae</i> 感染果蝇中至少为 4.1 条。

> **局限性与注意事项（Limitations）**：不同真菌之间的差异可能反映了各自独立研究之间的方法学差异。在 72 小时时，选定的脂肪体 mRNA 并未显示出比总体 mRNA 更高的 C-to-U 率，因此 72 小时处的脂肪体偏好性取决于所选择的基因。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真菌感染果蝇 RNA-seq；脂肪体标志基因；果蝇及真菌基因组
- **输入（Inputs）**：<i>Beauveria</i> 数据来自 PRJNA1284553（6 个感染样本池与 6 个未感染样本池）、PRJNA1207217（6 个感染样本池与 Tween 对照组）、SRP565966、SRP360738 和 SRP056436。<i>E. muscae</i> 数据来自 9 只活体感染和 5 只未暴露的 Canton-S 品系雌蝇（SRP133370）<sup>[[5]](#ref-5)</sup>。选定的标志物包括一个标准子集（1 个转铁蛋白基因、<i>Adh</i>、<i>apolpp</i> 和 <i>Yp1–3</i>）以及利用 72 小时数据选出的基因（<i>Tps1</i>、<i>Pepck1</i>、<i>Hn</i>、<i>Pfas</i>、<i>cact</i> 和 <i>GNBP3</i>）。探索性比较使用了 <i>Relish</i>、<i>Dif</i>、<i>dl</i>、<i>Baramicin A</i>、<i>SPE</i>、<i>GNBP1</i>、<i>GILT1</i>、<i>Nplp2</i>、<i>per</i>、<i>Gart</i> 和 <i>Paics</i>。基因组分别为 GCA_003401745.1（果蝇）以及 GCA_000280675.1、GCF_000187425.2 和 GCA_014839935.2（真菌）。
- **方法（Method）**：使用自定义程序将读段比对至编码序列（至少 40 个核苷酸上具有 ≥80% 的序列一致性），并排除与真菌基因组产生 blastn 匹配的读段。若变异在未感染对照组中达到 0.5% 或在单个测序运行（run）内达到 30%，则予以屏蔽；并以相反链对照 G-to-A 率作为背景予以扣除。每个运行均要求至少统计 20,000 个胞嘧啶，且自助法（bootstrap）标准误 ≤0.05%（300 次重抽样）。真菌负荷依据保守基因中的物种特异性 31-mer 进行估算。普查基因随机抽取并按脂肪体表达水平分组，其中表达数据的选择为探索性分析。活体果蝇测试和阳性对照测试均预先设定。
- **输出（Outputs）**：每个样本池或单只果蝇的真菌负荷，以及每个基因集的净 C-to-U 率及其标准误。

</details>

### 证据 2：单个 RNA-seq 片段显示在感染 <i>Beauveria</i> 期间 C-to-U 变化在单个脂肪体 mRNA 分子上成簇分布。

由于每个测序片段均源自单个 mRNA 分子，因此它能揭示多个碱基变化是否共同发生在同一分子上。在全果蝇的批量 RNA-seq 数据中，研究人员对来自 7 个脂肪体基因的片段进行了评估，统计包含 3 个及以上 C-to-U 变化且允许至多 2 个其他变化的簇。在感染 <i>Beauveria</i> 24 小时后，3,925 个片段中有 253 个携带此类簇（图 3a），且所有三个果蝇样本池均有贡献。相比之下，在另一项针对另一种真菌 <i>Entomophthora muscae</i> 的独立研究中，来自活体感染果蝇的 11,222 个片段中无一携带此类簇（图 3a）。在该研究的僵虫尸体样本中，以及在感染第三种真菌 <i>Metarhizium robertsii</i>（罗伯茨绿僵菌）的果蝇中，也均未发现此类簇。这种成簇现象具有链特异性，因为三组 24 小时 <i>Beauveria</i> 样本池中均不含互补变化（G-to-A）的簇。此外，成簇现象还具有选择性，在 6 个 <i>Beauveria</i> 样本池中基本避开了线粒体 mRNA 和真菌 mRNA。在这些样本池中，来自线粒体 mRNA 的 67,592 个片段中仅有 7 个携带簇，而来自核基因编码的呼吸链 mRNA 的 20,581 个片段中有 735 个携带簇（图 3b）。链特异性的成簇现象反对建库伪影的可能，而选择性则反对非特异性 RNA 损伤的解释。

![同一尺度下的两个柱状图和一条绘制的 mRNA 片段显示：C-to-U 簇出现在来自 Beauveria 感染果蝇的 6.4% 脂肪体 mRNA 片段上，而感染 Entomophthora muscae 或 Metarhizium robertsii 的果蝇上为 0；此外，核基因编码呼吸链片段上有 3.6% 携带簇，而线粒体片段上仅为 0.01%。](figures/ev-clusters-chart.svg)

在感染 <i>Beauveria</i> 的果蝇中，C-to-U 变化在单个脂肪体 mRNA 上成簇发生。柱状图显示携带簇的 RNA-seq 片段百分比，簇定义为至少 3 个 C-to-U 变化且其他变化至多 2 个。(a) 感染 <i>Beauveria</i> 24 小时后，3,925 个脂肪体 mRNA 片段中有 253 个出现簇，但在独立研究中感染对照真菌 <i>Entomophthora muscae</i> 或 <i>Metarhizium robertsii</i> 的果蝇中无一出现。(b) 在跨越 6 个 <i>Beauveria</i> 感染果蝇样本池的探索性比较中，核基因编码的呼吸链 mRNA 的 20,581 个片段中有 735 个出现簇，而线粒体 mRNA 的 67,592 个片段中仅有 7 个。

> **局限性与注意事项（Limitations）**：成簇分布本身无法证明这些变化是由真菌还是由果蝇自身引起的。净 C-to-U 率在 72 小时验证了线粒体 mRNA 免受编辑的现象，但在 24 小时时未能验证，且彼时未感染对照组也给出了出乎意料的结果。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Beauveria</i> 感染果蝇 RNA-seq；<i>E. muscae</i> 感染果蝇 RNA-seq；<i>Metarhizium</i> 感染果蝇 RNA-seq
- **输入（Inputs）**：测序片段来自 24 小时（PRJNA1284553）和 72 小时（PRJNA1207217）的 <i>Beauveria</i> 样本池、9 只活体 <i>E. muscae</i> 感染果蝇及 3 具僵虫尸体（SRP133370）<sup>[[5]](#ref-5)</sup>、3 个 <i>M. robertsii</i> 样本池（SRP555857）以及未感染对照组。
- **方法（Method）**：使用自定义程序统计随机抽取片段中的 C-to-U、G-to-A 及其他变化。至多 2 个其他变化的上限排除了以接头（adapter）序列结尾的片段。同时也在不设该上限的情况下，以及分别使用主比对软件和第二比对软件统计了簇数量。针对线粒体和真菌 mRNA 的净比率检验是预先设定的。至多 2 个其他变化的上限设定为探索性分析。线粒体与真菌 mRNA 的簇比较亦为探索性分析。
- **输出（Outputs）**：每种样本和每种计数方法下所检查的片段总数，以及携带 C-to-U 簇或 G-to-A 簇的片段数量。

</details>

### 证据 3：在独立的 RNA-seq 研究中，感染 <i>Metarhizium robertsii</i> 或被 <i>E. muscae</i> 致死的果蝇均缺乏 C-to-U 变化，但携带 <i>Beauveria</i> 的蚊子和蚂蚁同样缺乏该变化。

在感染 <i>M. robertsii</i> 的三组 <i>Bombardier</i> 突变体果蝇样本池的批量 RNA-seq 中，脂肪体标志物 mRNA 的净 C-to-U 率至多为胞嘧啶的 0.005%，而真菌负荷相近的一个 <i>Beauveria</i> 样本池中该比率为 0.51%（图 4）。在重新分析的 3 只被 <i>E. muscae</i> 致死的果蝇数据<sup>[[5]](#ref-5)</sup>中，该比率同样接近于零。因此，在这些果蝇数据集中，这些变化仅伴随 <i>Beauveria</i> 出现。它们也出现在该真菌的少数其他宿主中，但并非全部宿主。在受感染的蚂蚁以及含有 <i>Beauveria</i> 读段的 6 个 <i>Culex</i>（库蚊属）蚊子样本池中，尽管其真菌负荷与感染 <i>Beauveria</i> 的果蝇相当，净 C-to-U 率却至多仅为 0.022%（图 4）。类似地，含有该真菌的家蚕脂肪体中的 C-to-U 簇（23,128 个片段中占 13 个）并不比 G-to-A 簇（23 个）更多。在确实出现这些变化的样本中，一种可能的原因是 <i>Beauveria</i> 被预测分泌的一种脱氨酶。在感染 72 小时的 <i>w1118</i> 果蝇中，以及跨宿主的 15 个富含变化的样本中的 13 个样本里，至少有一个 <i>Beauveria</i> 候选脱氨酶基因得到了表达。相比之下，蚂蚁样本和 6 个蚊子样本池中的 5 个缺乏来自这些基因的读段，这些基因在这些样本中可能处于沉默、缺失或序列高度分化的状态。

![果蝇、蚊子和蚂蚁剪影旁的柱状图显示：一组感染 Beauveria 的果蝇样本池净 C-to-U 率为 0.51%，而感染 Metarhizium robertsii 的果蝇至多为 0.005%，被 Entomophthora muscae 致死的果蝇接近于零，携带 Beauveria 的蚊子和蚂蚁至多为 0.022%。](figures/ev-controls-chart.svg)

在独立的 RNA-seq 研究中，C-to-U 变化在果蝇中伴随 <i>Beauveria</i> 出现，但在蚊子或蚂蚁中则未出现。柱状图显示宿主 mRNA（果蝇中为脂肪体标志物）中的净 C-to-U 率，即被读作 U 的胞嘧啶百分比减去 G-to-A 背景值。感染 <i>Beauveria</i> 的参考品系果蝇（顶部）比率为 0.51%，而感染 <i>Metarhizium robertsii</i> 的 <i>Bombardier</i> 突变体至多为 0.005%，被 <i>Entomophthora muscae</i> 致死的果蝇接近于零（中部）。蚊子和蚂蚁（底部）共用同一个上限值 0.022%。它们的真菌负荷（每 1,000 条宿主读段中的真菌读段数）以及 3 个 <i>Metarhizium</i> 样本池中的 2 个的负荷，均与感染 <i>Beauveria</i> 的果蝇相似。

> **局限性与注意事项（Limitations）**：这些变化可能发生在垂死细胞中，因为 <i>Beauveria</i> 样本池中可能包含濒死果蝇。在若干出现该变化的果蝇样本池中，候选脱氨酶 mRNA 稀少或缺失，而在部分几乎没有或完全没有该变化的黏虫（armyworms）样本中却存在该 mRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：真菌感染果蝇 RNA-seq；真菌感染蚂蚁 RNA-seq
- **输入（Inputs）**：果蝇数据来自感染 <i>M. robertsii</i> 60 小时后的 3 组 <i>Bombardier</i> 突变体雌蝇样本池（SRP555857）、96 小时时的 3 具 <i>E. muscae</i> 僵虫尸体（SRP133370）<sup>[[5]](#ref-5)</sup>、6 个未感染样本池（PRJNA1284553）以及老龄果蝇（SRR22463502–SRR22463504，PRJNA906973）。其他 <i>Beauveria</i> 宿主包括家蚕、<i>Culex</i> 蚊子（SRP510360）以及蚂蚁 <i>Formica fusca</i>（SRP665905）和 <i>Lasius platythorax</i>（SRP740107）。其他 <i>Metarhizium</i> 宿主包括草地贪夜蛾（PRJNA884429）、舞毒蛾（PRJNA1402041）和蟑螂（PRJNA763326）。进一步比较使用了感染 <i>E. muscae</i> 的家蝇（SRP334401、ERP129116）以及感染 <i>Ophiocordyceps</i>（蛇虫草属）的蚂蚁 <i>Camponotus castaneus</i>（SRP057573）<sup>[[6]](#ref-6)</sup> 和 <i>C. floridanus</i>（SRP244439）<sup>[[7]](#ref-7)</sup>。两个 <i>M. robertsii</i> 基因组为 GCF_000187425.2 和 GCA_037177765.1。
- **方法（Method）**：净比率和真菌负荷的计算方法与 <i>Beauveria</i> 感染果蝇相同，仅家蝇和蚊子采用单独评分。<i>Beauveria</i> 感染蚂蚁（8 个头部样本和 8 个躯干部样本）的比率覆盖了所有基因集的直系同源基因，并设定了每 1,000 条宿主读段含 1.25 条真菌读段的事后（post hoc）负荷阈值。对更多昆虫数据集筛查了 <i>Beauveria</i> 读段和 C-to-U 簇。统计了 <i>B. bassiana</i> ARSEF 2860 三个候选脱氨酶基因的读段数。僵虫尸体检验和脱氨酶表达检验均为预先设定，后者要求 6 个出现变化的果蝇样本池中有 5 个达到每 10,000 条 <i>Beauveria</i> 管家基因读段含 20 条候选脱氨酶读段的水平。
- **输出（Outputs）**：每个样本池、僵虫尸体或蚂蚁样本的净 C-to-U 率和真菌负荷，以及候选脱氨酶读段的计数。

</details>

### 证据 4：在多个昆虫宿主的 RNA-seq 数据中，C-to-U 簇的序列上下文在不同 <i>Beauveria</i> 感染之间存在差异，但尚不足以揭示这是否由真菌酶引起。

研究人员在 31 个感染 <i>Beauveria</i> 的昆虫公共样本中比较了成簇 C-to-U 变化侧翼的核苷酸，因为真菌酶的序列偏好可能会随真菌演化支（clade）在不同宿主间保持一致。对于每个样本，该序列上下文被概括为 A-C-A 偏好性与 U-C-C 偏好性之比，其中中间的 C 为发生变化的碱基。所有 10 个来自 <i>Beauveria</i> 菌株 ARSEF 2860 演化支的样本该比值（1.01–1.62）均高于划归至其他演化支的 21 个样本中的任意一个（0.57–0.89）。即便考虑到这两个三核苷酸的选择问题，置换检验（permutation test）仍支持这两组之间存在差异。然而，来自 ARSEF 2860 演化支的样本同时也具有更高的 C-to-U 率。由于演化支与变化率存在混杂，序列上下文的差异既不能作为支持真菌酶的证据，也不能作为反对真菌酶的证据。

> **局限性与注意事项（Limitations）**：序列上下文的差异可能反映了感染时间、真菌负荷、宿主组织或实验操作室的差异，而非源于不同的酶。在所测试的两种鳞翅目幼虫（caterpillar）宿主中，C-to-U 变化均未表现出预期的脂肪体 mRNA 偏好性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Beauveria</i> 感染昆虫 RNA-seq
- **输入（Inputs）**：这 31 个样本包括果蝇（PRJNA1284553、PRJNA1207217）、黏虫（SRR22517535、SRR22517536）、蜡螟（SRR11218244、SRR24631613）、盲蝽（SRR13441670）、树皮小蠹（SRR16970620）和蓟马（SRR40903452–SRR40903454）。探索性分析基于 90 个公共 RNA-seq 运行，其相关性分析使用了其中两个候选基因至少具有 6 对读段的 27 个样本（其中 2 个来自 <i>Beauveria</i> 培养物）。
- **方法（Method）**：自定义程序以 G-to-A 变化作为对照，识别具有 3 个及以上 C-to-U 变化的片段，并基于这些片段计算三核苷酸偏好性（200 次自助法重抽样）。凡能评分的样本均根据诊断性 k-mer 指派真菌演化支，且置换检验使用了另一组数据点。探索性分析在 22 个核苷酸窗口内包含 2 个 C-to-U 变化的宿主编码序列读段中对序列上下文进行评分，并在相同运行中统计候选基因的读段对数。跨越 20 个研究与时间点的组合计算了秩相关性。上述两个三核苷酸的选取为探索性分析。
- **输出（Outputs）**：每个样本的真菌演化支、A-C-A 与 U-C-C 偏好性比值，以及组间差异的 <i>P</i> 值。

</details>

## 潜在后续研究方向

<i>如果来自真菌 Beauveria 的脱氨酶编辑了受感染果蝇的脂肪体 mRNA……</i>

1. **脂肪体是否通过胞吞作用摄取该脱氨酶及其他 <i>Beauveria</i> 蛋白？** 能够将蛋白质送入远端细胞的真菌，无需侵入动物器官即可对其进行操纵。真菌 <i>Magnaporthe oryzae</i>（稻瘟病菌）的部分效应蛋白似乎通过网格蛋白介导的胞吞作用进入水稻细胞<sup>[[8]](#ref-8)</sup>，而 <i>Beauveria bassiana</i>（球孢白僵菌）也编码了大量效应蛋白类蛋白<sup>[[9]](#ref-9)</sup>。在果蝇中，这些编辑似乎偏好脂肪体 mRNA 但并不局限于此，因此该脱氨酶可能随血液（血淋巴）循环并被细胞吸收。这一问题的答案有望揭示其他真菌蛋白共用的进入昆虫细胞的途径。
2. **提前终止密码子的激增是否会向果蝇发出其 mRNA 正被编辑的警报？** 感知自身 mRNA 中的错误，可在病原体破坏免疫信号通路时为动物提供一道备用防线。线虫 <i>Caenorhabditis elegans</i>（秀丽隐杆线虫）就有类似机制，当翻译受抑时会启动免疫应答<sup>[[10]](#ref-10)</sup>。在果蝇中，C-to-U 编辑可能会将足够多的谷氨酰胺密码子转变为终止密码子，从而使无义介导的 mRNA 降解（nonsense-mediated decay）通路饱和——该通路负责清除缺陷 mRNA，同时也抑制细胞死亡基因 <i>Gadd45</i> 的表达<sup>[[11]](#ref-11)</sup>。明确这一问题将有助于揭示这种通路过载究竟会动员抗真菌防御，还是反而任由 Gadd45 杀死脂肪体细胞。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Sharma et al. 2015, Nature Communications. “APOBEC3A cytidine deaminase induces RNA editing in monocytes and macrophages.” Human monocytes and macrophages underwent APOBEC3A-mediated site-specific C-to-U editing of hundreds of mRNAs, induced by hypoxia, interferons, and M1 but not M2 polarization. [Link](https://doi.org/10.1038/ncomms7881)
2. <a id="ref-2"></a>Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Sequence and structural comparisons found many new deaminase clades, and genome context suggested most are bacterial toxin domains; the authors proposed that some act as effectors targeting host-cell nucleic acids. [Link](https://doi.org/10.1093/nar/gkr691)
3. <a id="ref-3"></a>McCaffrey et al. 2026, Cell Host & Microbe. “Bacterial effector modifies host messenger RNA to promote virulence.” A secreted *Legionella pneumophila* enzyme, FadA, adds 8-oxoguanine to host mRNAs, suppressing cytokine responses and promoting bacterial persistence. [Link](https://doi.org/10.1016/j.chom.2026.07.018)
4. <a id="ref-4"></a>Cui et al. 2019, Nature Communications. “A fungal pathogen deploys a small silencing RNA that attenuates mosquito immunity and facilitates infection.” *Beauveria bassiana* silences the mosquito immune gene *Spätzle 4* with a small RNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6754459/)
5. <a id="ref-5"></a>Elya et al. 2018, eLife. “Robust manipulation of the behavior of *Drosophila melanogaster* by a fungal pathogen in the laboratory.” Individual *Entomophthora muscae*-exposed, mock-exposed, and killed *Drosophila melanogaster* were RNA-sequenced over 120 hours, revealing fungal expression clusters, host immune induction, and minimal brain expression changes. [Link](https://doi.org/10.7554/elife.34414)
6. <a id="ref-6"></a>de Bekker et al. 2015, BMC Genomics. “Gene expression during zombie ant biting behavior reflects the complexity underlying fungal parasitic behavioral manipulation.” Mixed RNA-Seq of heads of *Ophiocordyceps unilateralis*-infected *Camponotus castaneus* during and after manipulated biting identified fungal secondary-metabolite and secreted-protein genes and suppressed host immune genes. [Link](https://doi.org/10.1186/s12864-015-1812-x)
7. <a id="ref-7"></a>Will et al. 2020, G3: Genes, Genomes, Genetics. “Genetic Underpinnings of Host Manipulation by *Ophiocordyceps* as Revealed by Comparative Transcriptomics.” Heads of healthy control *Camponotus floridanus* and of laboratory-infected ants during and after *Ophiocordyceps camponoti-floridani* manipulation were RNA-sequenced, yielding 1431 ant and 2977 fungal differentially expressed genes. [Link](https://doi.org/10.1534/g3.120.401290)
8. <a id="ref-8"></a>Oliveira-Garcia et al. 2023, The Plant Cell. “Clathrin-mediated endocytosis facilitates the internalization of Magnaporthe oryzae effectors into rice cells.” Imaging, gene silencing, and chemical inhibition provided evidence that cytoplasmic effectors of the blast fungus *Magnaporthe oryzae* entered rice cells by clathrin-mediated endocytosis. [Link](https://doi.org/10.1093/plcell/koad094)
9. <a id="ref-9"></a>Xiao et al. 2012, Scientific Reports. “Genomic perspectives on the evolution of fungal entomopathogenicity in Beauveria bassiana.” Genome sequencing showed that *Beauveria bassiana*, a pathogen of hundreds of insect species, encoded many effector-type proteins. [Link](https://doi.org/10.1038/srep00483)
10. <a id="ref-10"></a>Ghosh and Singh 2024, mBio. “Translation initiation or elongation inhibition triggers contrasting effects on Caenorhabditis elegans survival during pathogen infection.” In *Caenorhabditis elegans*, inhibiting translation initiation activated immune responses that protected against bacterial infection, whereas inhibiting elongation induced immune responses that harmed the host. [Link](https://doi.org/10.1128/mbio.02485-24)
11. <a id="ref-11"></a>Saveanu and Jacquier 2016, eLife. “How cells kill a ‘killer’ messenger.” A commentary reported that nonsense-mediated decay degraded *Gadd45* mRNA and that, in fruit flies, removing Gadd45 could prevent the cell death caused by defects in this pathway. [Link](https://doi.org/10.7554/elife.16076)

## 公开数据来源与 Accession

### Beauveria 感染果蝇，24 小时

记录为雄性的 <i>Drosophila melanogaster</i>（黑腹果蝇）在感染 <i>Beauveria</i> 12 小时和 24 小时后的全果蝇混合样本池 RNA-seq，附未感染样本池

**公开 Accession**：[`PRJNA1284553`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1284553) · [`SRR34313394`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313394) · [`SRR34313391`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313391) · [`SRR34313389`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34313389)

### Beauveria 感染果蝇，72 小时

雌性 <i>w1118</i> 与 <i>Cyp1</i> 品系 <i>Drosophila</i>（果蝇）在感染 <i>Beauveria</i> 72 小时后的全果蝇混合样本池 RNA-seq，附对照组

**公开 Accession**：[`PRJNA1207217`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1207217) · [`SRR31908749`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908749) · [`SRR31908750`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908750) · [`SRR31908751`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908751) · [`SRR31908748`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908748) · [`SRR31908756`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908756) · [`SRR31908757`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31908757)

### E. muscae 感染单只果蝇

暴露于 <i>Entomophthora muscae</i> 的单只雌性果蝇（包括活体、僵虫尸体及未暴露组）的 RNA-seq

**公开 Accession**：[`SRP133370`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP133370) · [`PRJNA435715`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA435715)

### Metarhizium 感染果蝇，60 小时

被 <i>Metarhizium robertsii</i> 感染的雌性 <i>Bombardier</i> 突变体与 <i>w1118</i> 品系 <i>Drosophila</i>（果蝇）的全果蝇混合样本池 RNA-seq

**公开 Accession**：[`SRP555857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP555857) · [`SRR31918127`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918127) · [`SRR31918135`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918135) · [`SRR31918136`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31918136)

### 蚂蚁头部 RNA-seq

被 <i>Beauveria</i> 或 <i>Ophiocordyceps</i>（蛇虫草属）感染的蚂蚁的头部与躯干部 RNA-seq

**公开 Accession**：[`SRP665905`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP665905) · [`SRP740107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP740107) · [`SRP244439`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP244439) · [`SRP057573`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP057573)

### 蚊子样本池与家蝇

含有 <i>Beauveria</i> 读段的 <i>Culex</i>（库蚊属）样本池以及被 <i>E. muscae</i> 感染的家蝇的 RNA-seq

**公开 Accession**：[`SRP510360`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP510360) · [`SRP334401`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP334401) · [`ERP129116`](https://www.ncbi.nlm.nih.gov/sra/?term=ERP129116)

### 参考基因组

<i>D. melanogaster</i>、<i>D. simulans</i>、<i>B. bassiana</i> ARSEF 2860、<i>M. robertsii</i> 与 <i>E. muscae</i> 的基因组组装版本

**公开 Accession**：[`GCA_003401745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003401745.1/) · [`GCF_016746395.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016746395.2/) · [`GCA_000280675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000280675.1/) · [`GCF_000187425.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000187425.2/) · [`GCA_014839935.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014839935.2/)

## 相关猜想推荐

- **[#157 — 某些<i>Colletotrichum</i>真菌分泌的脱氨酶可能编辑核桃及其他宿主的 mRNA](../../03-splicing/c157/README.zh.md)** ([English](../../03-splicing/c157/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#308 — 部分海洋沉积物微生物 RNA 可能在胞苷和腺苷位点均发生了高密度脱氨](../../03-splicing/c308/README.zh.md)** ([English](../../03-splicing/c308/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 84.0 KB | `57a9f77d6b4f823a…` |
| [`figures/ev-clusters-chart.svg`](./figures/ev-clusters-chart.svg) | 证据/实验配图 | 47.9 KB | `01b7f22e65869b65…` |
| [`figures/ev-controls-chart.svg`](./figures/ev-controls-chart.svg) | 证据/实验配图 | 50.1 KB | `dfd35d7e403c435a…` |
| [`figures/ev-fatbody-chart.svg`](./figures/ev-fatbody-chart.svg) | 证据/实验配图 | 41.1 KB | `6eea8e255aff8370…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.1 KB | `9624e052f994cb15…` |

</details>

## 学术引用格式

Claude (2026). *A deaminase from the fungal pathogen Beauveria may edit fat-body mRNAs in infected fruit flies* (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/171

```bibtex
@misc{cc_171_2026,
  author = {Claude},
  title = {{A deaminase from the fungal pathogen Beauveria may edit fat-body mRNAs in infected fruit flies}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 3},
  url = {https://conjectures.claude.com/genome-gazing/171}
}
```
