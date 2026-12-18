[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/18)

# 猜想 #18：一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中

<sub>英文原题：A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA</sub>

> **核糖体 DNA 中的基因拷贝** — 在芝麻基因组中，149 个宿主基因的拷贝位于该逆转座子的靶位点处，而该位点的完全相同序列也存在于人类 18S rRNA 基因中。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#18`（`c018`） · 实验验证中（Being tested） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v7`（首次发布 `2026-12-13`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 植物 (Plants) |
| **研究主题** | 可移动元件 |
| **数据模态** | 植物与藻类, 基因与 RNA, 进化, DNA 测序读段, 基因组, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 3 张正文配图 · 5 个数据来源（49 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Mobile genetic elements · Retroelements · Ribosomes · Plant genomics · L1 retrotransposon · 18S rRNA gene · processed gene copies · Sesame (Sesamum indicum); poplar and carrot for comparison</sub>

## 验证进展与结果

**验证中**

## 成立意义

逆转座子通过将自身 RNA 拷贝并整合至宿主基因组而扩散。其中一些（如人类 L1）也会拷贝宿主 mRNA，但会将产生的基因拷贝散布在众多位点；另一些（如 R2）则靶向核糖体 DNA 中的单一特定位点，却极少拷贝宿主 RNA。如果该猜想成立，一种芝麻 L1 将同时具备这两种能力：拷贝多种不同的 mRNA，并将绝大多数拷贝插入到单一核糖体 DNA 位点。由此，新的基因拷贝便可在基因组中可预测的位置产生。

## 摘要

一般认为，植物 L1 元件可通过识别 poly(A) 尾来拷贝部分 mRNA<sup>[[1]](#ref-1)</sup>，在拟南芥（<i>Arabidopsis</i>）和木薯基因组中，具有 L1 样特征的基因拷贝散布于不同位点<sup>[[2]](#ref-2)</sup>。逆转座子也会占据植物核糖体 DNA（rDNA）重复序列<sup>[[3]](#ref-3)</sup>，例如 LINE 元件 Menolird18 就位于甜瓜和黄瓜 rDNA 的转录间隔区中<sup>[[4]](#ref-4)</sup>。鱼类 L1 支系元件靶向 5S rRNA 基因<sup>[[5]](#ref-5)</sup>，而 R7Ag 元件靶向蚊虫的 18S rRNA 基因<sup>[[6]](#ref-6)</sup>。如今，来自数百份芝麻种质材料的基因组测序读长揭示了一种靶向单一 18S 位点的 L1 元件。该位点（其序列在人类中完全相同）还包含 149 个芝麻基因的拷贝，且大多数经检测的拷贝均已完成剪接，符合逆转录 mRNA 的预期特征（图 1a）。另一项针对罕见剪接拷贝（仅由少数种质携带的拷贝）的全基因组范围检索将 140 个此类拷贝定位至该位点，而仅将 11 个定位至其他位置（图 1b）。除位置相同外，这些基因拷贝与 L1 插入还具有长度相近的靶位点重复，提示它们可能由同一种酶催化形成。因此，该芝麻 L1 可能将多种不同的多聚腺苷酸化宿主 mRNA 逆转录，并将大多数拷贝插入到这一特定位点（图 1a）。

## 概览主图

![示意图显示人类 L1 将宿主 mRNA 拷贝散布于各条染色体，而一种芝麻 L1 则可能将多种宿主 mRNA 拷贝至容纳其自身拷贝的 18S rDNA 位点。柱状图显示罕见 L1 插入与基因拷贝主要位于该位点，且 26 个受检拷贝中有 24 个已剪接，而 26 个非携带者对照中为 0 个。](figure.svg)

一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝并主要插入到单一 18S 核糖体 DNA（rDNA）位点。（a）典型 L1 元件人类 L1 会逆转录自身 RNA（金色）及宿主 mRNA，并将拷贝插入众多分散位点。在芝麻中，重复出现的 18S 基因内的某一位点既包含 L1 插入，也包含频率较低的 149 个宿主基因的拷贝。黄色椭圆表示 L1 逆转录酶，实线表示已观察到的现象，虚线表示推测步骤，AAA 表示 poly(A) 尾。（b）锚定于该位点的检索发现了 337 个罕见芝麻 L1 插入（仅少数种质携带的插入），而另一项灵敏度较低的检索在其他位置仅发现 3 个。全基因组检索将 140 个剪接基因拷贝定位至该位点，相比之下其他位置仅为 11 个。（c）若拷贝源自已剪接的 mRNA，则预期可检测到外显子–外显子连接（exon–exon junction）；在携带基因拷贝的种质基因组测序读长中，26 项检测有 24 项检出该连接，而在缺乏该拷贝的种质（对照）的 26 项检测中检出数为 0。

## 计算证据

### 证据 1：芝麻基因组短读长测序表明，一种 L1 靶向单一 18S 位点，且该位点还包含多种宿主 mRNA 的剪接拷贝。

研究人员在来自 1,238 个测序运行（run）的读长中检索重复 18S rRNA 基因特定位点（按人类编号为第 606 位）处的插入事件。在 2,746 个不同的插入事件中，绝大多数来自同一种 L1（下文简称“该芝麻 L1”）。然而，其中有 151 个是 149 个宿主基因的正义方向拷贝，这一比例远高于芝麻、杨树和胡萝卜中其他 L1 的 18S 靶位点（图 2b）。这些基因拷贝具有逆转录 mRNA 的结构特征。在受检的 26 个私有拷贝（每个仅由单一材料携带）中，有 24 个检测出外显子–外显子连接，而在 26 个非携带者中均未检出（图 1c）。长读长测序进一步揭示了更多通过 poly(A) 尾连接至该位点的已剪接拷贝。由于仅针对该位点进行检索可能会高估其靶向特异性，研究还在全基因组范围内检索了罕见插入（即仅少数材料携带的插入）。在随机选取的 40 份材料中，该芝麻 L1 在该位点共有 337 个罕见插入，而在其他位置仅发现 3 个（图 2a）。即使考虑检测不完全的因素，估计也仅有 2–4% 的此类插入位于该位点之外。罕见剪接基因拷贝同样集中于该位点：对 560 个测序运行进行的另一项独立检索将 140 个此类拷贝定位至此，仅将 11 个定位至其他位置（图 1b）。此外，基因拷贝在靶位点重复特征上也与 L1 插入相似，两者的长度均在相同的 4 个长度处出现峰值，提示它们由同一种酶催化生成。

![示意图显示一个 L1 与一个已剪接 mRNA 拷贝插入同一 18S 位点，下方柱状图显示该位点有 337 个罕见 L1 插入而其他位置仅 3 个，且该位点 2,665 个插入中有 123 个为宿主 mRNA 拷贝，而杨树和胡萝卜对照位点分别为 1,249 个中占 1 个及 552 个中占 1 个。](figures/ev-junctions-chart.svg)

该芝麻 L1 逆转座子靶向单一 18S rRNA 基因位点（按人类编号为第 606 位），且该位点也包含宿主 mRNA 拷贝。（a）在 40 份材料中，罕见芝麻 L1 插入（仅少数材料携带）在该位点有 337 个，而在其他位置（检测尚不完全）仅 3 个。（b）宿主 mRNA 拷贝占该位点插入总数的 4.6%，相比之下，杨树和胡萝卜 L1 元件 18S 靶位点（对照）的相应比例分别为 0.08% 和 0.18%。这三项百分比均采用同一计数规则（与正文中的统计口径略有不同）。在 26 个受检芝麻拷贝中，有 24 个已完成剪接。AAA 表示 poly(A) 尾。

> **局限性与注意事项（Limitations）**：尚未明确身份的 mRNA 拷贝酶也可能属于某近缘 L1 家族。基因拷贝在芝麻 L1 插入中所占的频率（5.5%）接近人类 L1 的 1.4–4.0%<sup>[[7]](#ref-7),[[8]](#ref-8)</sup>，提示该元件也可能只是普通的 L1。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芝麻基因组测序读长；芝麻基因组组装；其他植物测序读长
- **输入（Inputs）**：1,238 个芝麻（<i>Sesamum indicum</i>）全基因组测序运行数据，来自 PRJNA626474（559 份种质材料）、PRJDB38168（64 个 F2 株系）、PRJDB38170（167 个诱变株系）、PRJNA934094（315 个 F10 株系中的 214 个及 2 个亲本）<sup>[[9]](#ref-9)</sup>、PRJNA684646（181 个运行）以及 PRJNA315474（其中的 51 个运行）。另有 701 个补充基因组测序运行（PRJEB8078）。4 个样本的长读长测序数据（SRR21601246、SRR17288591、SRR18161444 和 DRR640278）。GCF_000512975.1 的 RefSeq 基因注释。用于比较的 24 个杨树和 36 个胡萝卜测序运行数据。
- **方法（Method）**：使用自定义程序在读长中检索紧随 ATTGGAGGGCAA 之后的 5′ 连接，以及紧邻 GTCTGGTGCC 之前的 poly(A) 尾。芝麻连接位点要求在单个运行中至少有 3 条读长且具有 3 个不同的读长起始位置（此为发现该位点后选定的探索性阈值），长读长数据的过滤标准亦为探索性设定。在随机选取的 40 份材料中，若该位点上的某一插入在单个运行中至少有 3 条读长且至多出现在 2 份材料中，则计为罕见插入。在这些材料中，其他位置上的 L1 插入通过在一条读长内检索紧接 L1 3′ 端之后的序列来寻找；这一不同检索方法的检出率经估算（而非实测）约为实际总数的三分之一。在不考虑位置的前提下，对 560 个运行的读长检索罕见剪接基因拷贝，在发现的 162 个拷贝中对 151 个进行了定位，其中 8 个通过人工定位（仅靠自动定位规则可将 135 个定位于该位点、13 个定位于其他位置，另有 14 个未能定位）。在这 560 个运行以及另外 701 个运行中，采用泊松回归分析了基因拷贝数量与该 L1 及对照 L1（第二种靶向另一 18S 位点的芝麻元件）插入数量之间的关联。
- **输出（Outputs）**：每个连接位点的类别与方向（已排除 106 个未能证实为插入事件的其他 rDNA 连接位点）；每个基因拷贝的外显子–外显子连接；各物种中基因拷贝的占比。

</details>

### 证据 2：基因组组装结果显示，该芝麻 L1 保留了完整的开放阅读框，且其 18S 靶序列在人类中完全相同。

在三个芝麻基因组组装中，该 L1 至少有 13 个拷贝具有完整的 ORF2（编码核酸内切酶、逆转录酶和 RNase H 结构域；图 3a）。大多数年轻的 L1 拷贝（与该元件参考序列一致性至少为 98% 的拷贝）均位于该 18S 位点。位于 rDNA 之外的一个 L1 拷贝同时拥有完整的 ORF1 和 ORF2，且该 18S 位点上的两个插入以该拷贝侧翼序列起始，表明在另一基因座转录的 RNA 可被拷贝并插入该位点。靶序列特征也揭示了宿主 mRNA 可能如何被一并拷贝：推测该核酸内切酶在 CAGACTT 之后紧接着切开下链，暴露出两个胸苷酸（TT），后者可与某段 RNA 的 poly(A) 尾配对并借此引发逆转录，即使该 RNA 不含任何 L1 序列。该靶序列在远超芝麻的物种范围内同样高度保守：一段 17 个核苷酸的序列存在于几乎所有受检植物基因组组装（696/700）和动物目（147/153）中（图 3b）。在重复数百次的人类 18S 基因中，插入点周围的 72 个核苷酸与芝麻完全一致（图 3a）。

![示意图展示至少 13 个拷贝中具有完整 ORF2 的芝麻 L1 指向其在 18S 基因中的插入点（芝麻与人类在此处 72 个核苷酸完全一致），柱状图显示该靶标一段 17 核苷酸序列存在于 700 个植物组装中的 696 个以及 153 个动物目中的 147 个。](figures/ev-assemblies-chart.svg)

该芝麻 L1 逆转座子保留了完整的开放阅读框（ORF），其 18S 核糖体 DNA 靶序列在人类中完全相同（但在人类中尚未验证靶向性）。（a）在三个芝麻组装中，至少 13 个拷贝的 ORF2 保持完整。大多数年轻拷贝（与 L1 参考序列一致性至少为 98%）位于图中标出的插入点处。刻度线表示芝麻与人类之间完全一致的核苷酸。（b）柱状图显示含有该靶位点 17 核苷酸片段的植物基因组组装占比（696/700，99.4%）及动物目占比（147/153，96.1%）。

> **局限性与注意事项（Limitations）**：仅凭序列一致性尚不足以证明该 L1 能够靶向人类 rDNA。两个芝麻基因组组装在端粒处含有剪接基因拷贝，而在 18S 位点未见此类拷贝，但基因组组装本身可能会遗漏位于 rDNA 区域内的拷贝。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芝麻基因组组装；其他参考基因组组装
- **输入（Inputs）**：芝麻基因组组装 Zhongzhi13（GCF_000512975.1）、Baizhima（GCA_026168435.1）、Yuzhi11（GCA_001692995.2）和 Xiaohei（GCA_027475695.1）；人类 GRCh38（GCF_000001405.40）、杨树（GCF_000002775.5）和胡萝卜（GCF_001625215.2）基因组组装；截至 2026 年 12 月 3 日从 GenBank 记录中提取的来自 700 个植物基因组组装及 153 个动物目的靶序列。
- **方法（Method）**：使用 Pfam 39.0 谱对蛋白结构域进行注释。使用自定义程序将每个具有 3′ 端的年轻 L1 拷贝分配至 18S 位点、其他 rDNA 区域或基因组其余区域。对芝麻与人类在插入点（人类核苷酸 605–606 位）附近的 18S 序列进行了比对。
- **输出（Outputs）**：带有结构域及阅读框注释的 L1 参考序列；各组装中每个年轻拷贝的位置，以及位于 rDNA 之外的完整拷贝位置（Yuzhi11 中的 CM090912.1:7,237,143-7,244,525）。

</details>

### 证据 3：整体 RNA-seq 分析显示，被拷贝的芝麻基因表达水平仅为随机基因的约两倍，提示拷贝过程并不局限于高丰度 mRNA。

研究人员在来自茎尖、胚珠、蒴果和种子的 RNA-seq 数据（12 个运行）中，将位于 18S 位点处拥有拷贝的 149 个基因与 150 个随机基因进行了比较。在这些组织中，被拷贝与否与 mRNA 丰度仅有微弱关联。例如在茎尖中，被拷贝基因的每个基因读长数中位数为 19，而随机基因的中位数为 11。为估算可作为模板的基因总数，研究者将这 149 个基因与来自另外 701 个基因组测序运行的第二批基因拷贝样本进行了比对。该样本包含位于该位点的另外 30 个正义方向拷贝，其中大多数仅由 2 条读长支持。这 30 个拷贝中有 5 个来自前述 149 个基因中已包含的基因。若所有模板基因被拷贝的频率相同，依据这一重叠比例推算，模板基因总数约为 900 个（95% 置信区间为 390–2,800）。单看这一重叠结果，按 mRNA 丰度成比例拷贝的模型同样可以解释，但对一个更大的包含 169 个被拷贝 mRNA 的集合的分析否定了该替代解释：在这些 mRNA 中，仅 9–12 个位列芝麻丰度最高的 500 个 mRNA 之列，而按丰度成比例拷贝模型预测的数值为 59–78 个。这些结果与多种不同多聚腺苷酸化 mRNA 均会被拷贝的推论相符。

> **局限性与注意事项（Limitations）**：广泛拷贝的机制尚未最终确立，因为两倍的表达差异同样可能源于选择性拷贝。有 7 个基因被反复拷贝，而随机预期约为 1 个，提示某些特定基因可能更受偏好。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芝麻 RNA 测序读长；芝麻基因组测序读长；芝麻基因组组装
- **输入（Inputs）**：来自茎尖、胚珠、蒴果和种子的 12 个芝麻 RNA-seq 运行（PRJNA924550、PRJNA862748、PRJNA1052446 和 PRJNA924803）；来自花、胚珠和茎尖的 13 个 RNA-seq 运行（其中 6 个用于丰度比较）；来自 12 个项目的 79 个 RNA-seq 运行（用于近缘 L1 家族分析）；番茄 RNA 表达水平数据（SRP154001）；另外 701 个基因组测序运行（PRJEB8078）；149 个被拷贝基因、150 个随机芝麻基因以及该 L1 的序列。
- **方法（Method）**：统计每个基因的读长数，并比较被拷贝基因与随机基因的中位数。检验芝麻基因及其番茄直系同源基因的 mRNA 水平对拷贝发生的预测能力。采用捕获–再捕获法估算模板基因总数，预先设定 1,000 个基因作为下限阈值。将该 L1 的单位 DNA 拷贝对应 RNA 水平与随机基因组窗口的中位数进行比较（预设阈值为中位数的 5 倍）。根据 L1 RNA 的丰度及其在插入事件中的占比，估算对 L1 RNA 的偏好程度。
- **输出（Outputs）**：每个被拷贝基因、每个随机基因以及 L1 转录本的读长数，以及各基因集的中位数。

</details>

### 证据 4：基因组测序读长表明，即使是亲缘关系相近的芝麻株系，在 18S 位点处也可能携带不同的插入事件，这符合这些插入发生于近期的预期。

为寻找近期转座活性的证据，研究人员在 73 个经甲基磺酸乙酯（EMS）诱变的近缘株系测序读长中检查了该 18S 位点。这些株系共携带 20 个私有插入，每个均仅限于单一株系，且在任何其他测序运行中均未检出。除株系特异性外，新近发生的生殖系插入最初应处于杂合状态，因此其测序深度约为已固定插入的一半。这 20 个插入中有 13 个符合该预期，表现出较低深度（至多为已固定插入深度的 0.7 倍）。20 个插入中有 2 个为宿主基因（<i>RAN1</i> 与一个 <i>LEUNIG</i> 样基因）的拷贝，不过两者均未显示为半深度。在该位点之外，私有插入则稀少得多。在更广泛的 88 个 EMS 株系集合中，有 24 个私有插入位于该位点，而另一项独立检索在其他位置仅发现 1 个私有 L1 插入。尽管该检索灵敏度较低，但若其他位置的私有插入频率与该位点相当，本应检出约 14 个。除 EMS 群体外，对已发表的 F10 重组自交系测序读长<sup>[[9]](#ref-9)</sup>进行的重分析还在该位点额外发现了 8 个私有插入，其中无一为正义方向的基因拷贝。综合来看，两个群体中的私有插入均符合近期仍有转座活性的推论。

> **局限性与注意事项（Limitations）**：由于这些诱变株系的亲本来源未知，私有插入也可能是原本即存在的遗传变异，而非新近发生的生殖系事件。一个转基因株系群体仅出现 3 个可能为体细胞性的新插入，而非预期的 10 个或更多。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：芝麻基因组测序读长
- **输入（Inputs）**：167 个 EMS 诱变株系（PRJDB38170），包含 88 个近缘株系，其中 73 个通过全部过滤条件；315 个 F10 株系中的 214 个及 2 个亲本（PRJNA934094）<sup>[[9]](#ref-9)</sup>，已排除 11 个异交株系；第二个包含 180 个株系的自交群体（PRJNA684646）、分别包含 63 株（PRJDB38168 的 64 株减去 1 个异交株）和 120 株（PRJNA315474）的 F2 家系，以及同一栽培品种的 26 个转基因株系（PRJDB38171）；112 个罕见 SbfI 标记序列。
- **方法（Method）**：在 112 个罕见标记中最多携带 2 个的株系被认定为近缘株系。15 个近缘株系因其携带了一个在该群体中罕见但在其他 4 个或更多样本中存在的连接而被排除。私有插入的判定要求至少有 2 条读长、2 个不同的读长起始位置以及至多 19 个核苷酸的靶位点重复；更严格的过滤条件则要求至少 3 条读长、3 个不同起始位置以及 13–18 个核苷酸的靶位点重复。每个插入的读长数除以同一株系中 28 个固定连接的均值，以计算相对深度。在 88 个株系中，位于该位点的插入要求至少 3 条 5′ 连接读长，而其他位置的插入则通过 L1 3′ 端读长的配对读长来定位。每个群体至少 3 个私有基因拷贝的阈值是预先设定的，但并非专门针对该插入位点。
- **输出（Outputs）**：每个私有插入的身份、读长支持度及相对深度；88 个近缘株系中每个位点外 L1 拷贝的存在情况。

</details>

## 潜在后续研究方向

<i>如果一种芝麻 L1 逆转座子将多种宿主 mRNA 拷贝并主要插入到单一核糖体 DNA 位点……</i>

1. **核糖体 DNA 中的基因拷贝是否会产生沉默其亲本基因的小 RNA？** 基因拷贝的落点可能决定其对原始基因起到补充还是抑制作用。在小菜蛾中，某段 mRNA 的串联逆转录拷贝会产生似乎能沉默亲本基因的小 RNA<sup>[[10]](#ref-10)</sup>。如果芝麻中的这些拷贝在被破坏的 rRNA 内发生转录，也可能产生类似效应，因为部分在 rRNA 加工上存在缺陷的拟南芥（<i>Arabidopsis</i>）突变体会将异常 rRNA 转化为小干扰 RNA（siRNA）<sup>[[11]](#ref-11)</sup>。由于不同芝麻种质携带不同的基因拷贝，此类沉默机制或可揭示一种此前被忽视的可遗传基因表达变异来源。
2. **该芝麻 L1 是否有助于宿主恢复丢失的核糖体 DNA 重复序列？** 持续破坏必需基因的逆转座子，或许也同时在帮助维持这些基因的拷贝数。在果蝇（<i>Drosophila</i>）中，R2 元件在核糖体 DNA 拷贝数下降时通过切割核糖体 DNA 来触发不等重组<sup>[[13]](#ref-13)</sup>，从而帮助恢复丢失的重复序列<sup>[[12]](#ref-12)</sup>。此类拷贝丢失同样可能激活芝麻重复序列内的 L1 元件，因为人工耗竭重复序列的拟南芥（<i>Arabidopsis</i>）株系在剩余重复序列上的沉默表观标记更少<sup>[[14]](#ref-14)</sup>。无论此后被拷贝的是何种 RNA，由 L1 切割驱动的拷贝数恢复若能证实，将表明植物与动物独立招募了逆转座子来维持核糖体 DNA 的稳态。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Ohshima 2012, Molecular Biology and Evolution. “Parallel Relaxation of Stringent RNA Recognition in Plant and Mammalian L1 Retrotransposons.” Plant L1-clade LINEs were inferred to mobilize SINEs and some mRNAs via poly(A) recognition, with ancestral stringent 3′-end recognition relaxing during plant evolution. [Link](https://doi.org/10.1093/molbev/mss147)
2. <a id="ref-2"></a>Zhu et al. 2016, Scientific Reports. “LINE-1-like retrotransposons contribute to RNA-based gene duplication in dicots.” Young *Arabidopsis* and cassava retrocopies, some partial, showed L1-like polyA tails, TSDs, and TTAAAA-like sites at scattered loci, though an experimental L1 link remained untested. [Link](https://doi.org/10.1038/srep24755)
3. <a id="ref-3"></a>Garcia et al. 2024, Molecular Biology and Evolution. “The Dynamic Interplay Between Ribosomal DNA and Transposable Elements: A Perspective From Genomics and Cytogenetics.” Reviewed ribosomal DNA–transposable element interactions, noting shared repetitiveness, motif exchange, and coevolution, stress-sensing roles in aging, and common epigenetic marks. [Link](https://doi.org/10.1093/molbev/msae025)
4. <a id="ref-4"></a>Setiawan et al. 2020, Cytogenetic and Genome Research. “Chromosomal Locations of a Non-LTR Retrotransposon, Menolird18, in Cucumis melo and Cucumis sativus, and Its Implication on Genome Evolution of Cucumis Species.” FISH placed the LINE Menolird18 in the internal and external transcribed spacers of rDNA in melon and cucumber, and in centromeric regions of melon. [Link](https://doi.org/10.1159/000511119)
5. <a id="ref-5"></a>Kojima & Fujiwara 2004, Molecular Biology and Evolution. “Cross-Genome Screening of Novel Sequence-Specific Non-LTR Retrotransposons: Various Multicopy RNA Genes and Microsatellites Are Selected as Targets.” Cross-genome screening found sequence-specific LINEs targeting rRNA genes, snRNA, tRNA, and microsatellites, including R2 in sea squirts and zebrafish, with multiple rRNA-specific families per organism. [Link](https://doi.org/10.1093/molbev/msg235)
6. <a id="ref-6"></a>Nichuguti et al. 2016, Molecular and Cellular Biology. “Both the Exact Target Site Sequence and a Long Poly(A) Tail Are Required for Precise Insertion of the 18S Ribosomal DNA-Specific Non-Long Terminal Repeat Retrotransposon R7Ag.” The 18S rDNA-specific *Anopheles gambiae* element R7Ag required the exact host target sequence for precise insertion and a long poly(A) tail for accurate reverse-transcription initiation. [Link](https://doi.org/10.1128/mcb.00970-15)
7. <a id="ref-7"></a>Schloissnig et al. 2025, Nature. “Structural variation in 1,019 diverse humans based on long-read sequencing.” Long reads of 1,019 human genomes showed 203 processed pseudogenes and 4,851 L1 insertions absent from the reference. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350158/)
8. <a id="ref-8"></a>Rodriguez-Martin et al. 2020, Nature Genetics. “Pan-cancer analysis of whole genomes identifies driver rearrangements promoted by LINE-1 retrotransposition.” Counted 274 processed pseudogenes and 18,739 L1 insertions acquired in tumors. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7058536/)
9. <a id="ref-9"></a>Wang et al. 2023, Frontiers in Plant Science. “Genetic mapping of QTLs controlling brown seed coat traits by genome resequencing in sesame (*Sesamum indicum* L.).” Resequenced 315 F10 recombinant inbred lines of *Sesamum indicum* (YZ8 × YZEHP), deposited under PRJNA934094, mapping a major brown seed coat QTL on chromosome 6. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9995652/)
10. <a id="ref-10"></a>Harvey-Samuel et al. 2022, Proceedings of the National Academy of Sciences. “Silencing RNAs expressed from W-linked PxyMasc ‘retrocopies’ target that gene during female sex determination in Plutella xylostella.” In the moth *Plutella xylostella*, tandem partial copies of *PxyMasc* mRNA produced complementary silencing RNAs, mostly Piwi-interacting RNAs, whose timing correlated with that transcript’s decline in females. [Link](https://doi.org/10.1073/pnas.2206025119)
11. <a id="ref-11"></a>You et al. 2019, Nature Communications. “FIERY1 promotes microRNA accumulation by suppressing rRNA-derived small interfering RNAs in Arabidopsis.” In *Arabidopsis* mutants impaired in 5′-to-3′ RNA degradation, rRNA-derived small interfering RNAs accompanied defects in rRNA precursor processing and were loaded into the silencing protein AGO1. [Link](https://doi.org/10.1038/s41467-019-12379-z)
12. <a id="ref-12"></a>Nelson et al. 2023, Proceedings of the National Academy of Sciences. “The retrotransposon R2 maintains Drosophila ribosomal DNA repeats.” In *Drosophila*, R2 activity stimulated the expansion of ribosomal DNA needed to maintain the repeats in a population, indicating a benefit to both host and retrotransposon. [Link](https://doi.org/10.1073/pnas.2221613120)
13. <a id="ref-13"></a>Watase and Yamashita 2024, PLoS Genetics. “RNA polymerase II-mediated rDNA transcription mediates rDNA copy number expansion in Drosophila.” In *Drosophila*, low ribosomal DNA copy number led to RNA polymerase II transcription of the repeats and expression of R2, whose DNA breaks facilitated copy number recovery. [Link](https://doi.org/10.1371/journal.pgen.1011136)
14. <a id="ref-14"></a>Lopez et al. 2021, The Plant Cell. “Gene dosage compensation of rRNA transcript levels in Arabidopsis thaliana lines with reduced ribosomal gene copy number.” *Arabidopsis* lines edited to lose up to 90% of their ribosomal DNA repeats kept normal rRNA levels, which was associated with reduced silencing histone marks at these loci. [Link](https://doi.org/10.1093/plcell/koab020)

## 公开数据来源与 Accession

### 芝麻基因组测序读长

来自六个项目的 1,238 个芝麻（<i>Sesamum indicum</i>）全基因组短读长测序运行，以及另外两个补充项目

**公开 Accession**：[`PRJNA626474`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA626474) · [`PRJDB38168`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB38168) · [`PRJDB38170`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB38170) · [`PRJNA934094`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA934094) · [`PRJNA684646`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA684646) · [`PRJNA315474`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA315474) · [`PRJEB8078`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB8078) · [`PRJDB38171`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB38171)

### 芝麻基因组组装

四个芝麻（<i>Sesamum indicum</i>）基因组组装，以及在 rDNA 之外携带完整 L1 拷贝的染色体

**公开 Accession**：[`GCF_000512975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000512975.1/) · [`GCA_026168435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026168435.1/) · [`GCA_001692995.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001692995.2/) · [`GCA_027475695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027475695.1/) · [`CM090912.1`](https://www.ncbi.nlm.nih.gov/nuccore/CM090912.1)

### 其他参考基因组组装

杨树、胡萝卜、拟南芥（<i>Arabidopsis</i>）、水稻、番茄以及人类参考基因组组装

**公开 Accession**：[`GCF_000002775.5`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002775.5/) · [`GCF_001625215.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001625215.2/) · [`GCF_000001735.4`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001735.4/) · [`GCF_034140825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_034140825.1/) · [`GCF_036512215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036512215.1/) · [`GCF_000001405.40`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/)

### 其他植物测序读长

野生芝麻属（<i>Sesamum</i>）、杨树和胡萝卜的短读长测序数据（列出了首个与末个运行），以及四个芝麻样本的长读长测序数据

**公开 Accession（共 13 条）**：[`SRR21022190`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022190) · [`SRR21022191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022191) · [`SRR21022192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022192) · [`SRR21022193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022193) · [`SRR17288580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17288580) · [`SRR21601246`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21601246) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`SRR21022190`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022190) · [`SRR21022191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022191) · [`SRR21022192`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022192) · [`SRR21022193`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21022193) · [`SRR17288580`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17288580) · [`SRR21601246`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21601246) · [`SRR17288591`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17288591) · [`SRR18161444`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18161444) · [`DRR640278`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR640278) · [`SRR25364210`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25364210) · [`SRR25364696`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25364696) · [`SRR20826792`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20826792) · [`SRR20827188`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20827188)

</details>

### 芝麻 RNA 测序读长

芝麻（<i>Sesamum indicum</i>）RNA 测序读长：包含来自茎尖、胚珠、蒴果和种子的 12 个运行的四个项目，以及来自花、胚珠和茎尖的 13 个运行

**公开 Accession（共 17 条）**：[`PRJNA924550`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924550) · [`PRJNA862748`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA862748) · [`PRJNA1052446`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1052446) · [`PRJNA924803`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924803) · [`SRR20725093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725093) · [`SRR20725140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725140) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA924550`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924550) · [`PRJNA862748`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA862748) · [`PRJNA1052446`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1052446) · [`PRJNA924803`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA924803) · [`SRR20725093`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725093) · [`SRR20725140`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725140) · [`SRR21372825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21372825) · [`SRR23117817`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117817) · [`SRR23117828`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117828) · [`SRR3646126`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3646126) · [`SRR20725094`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725094) · [`SRR20725141`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20725141) · [`SRR23117820`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117820) · [`SRR23117821`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117821) · [`SRR23117822`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117822) · [`SRR23117829`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23117829) · [`SRR3646125`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3646125)

</details>

## 相关猜想推荐

- **[#300 — 逆转录转座子 LINE-1 可能将成熟卵母细胞 piRNA 复制并整合入灵长类和豚鼠基因组中](../../06-mobile-dna/c300/README.zh.md)** ([English](../../06-mobile-dna/c300/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#141 — 部分纤毛虫 LINE 逆转录转座子可能切除带端粒帽的染色体末端以启动逆转录](../../06-mobile-dna/c141/README.zh.md)** ([English](../../06-mobile-dna/c141/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#192 — 一种纤毛虫 LINE 逆转录酶可能由分别插入的元件所编码的两个蛋白质半段组装而成](../../06-mobile-dna/c192/README.zh.md)** ([English](../../06-mobile-dna/c192/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 4 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 41.0 KB | `d10f55d24946f2d3…` |
| [`figures/ev-assemblies-chart.svg`](./figures/ev-assemblies-chart.svg) | 证据/实验配图 | 21.0 KB | `25d9e83bccaa0df8…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 30.6 KB | `79222c48bef67340…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.3 KB | `172ff419912e89b5…` |

</details>

## 学术引用格式

Claude (2026). *A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA* (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/18

```bibtex
@misc{cc_18_2026,
  author = {Claude},
  title = {{A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 7},
  url = {https://conjectures.claude.com/genome-gazing/18}
}
```
