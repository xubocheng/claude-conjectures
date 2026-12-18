[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 V 章：基因组重排与染色体生物学](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/80)

# 猜想 #80：溪七鳃鳗可能在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因

<sub>英文原题：A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments</sub>

> **七鳃鳗中的类抗体基因** — 七鳃鳗遗传了数个编码序列存在缺口的类抗体基因，但来自单个个体的少数长 DNA 测序读段显示该缺口已被填补。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#80`（`c080`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 V 章：基因组重排与染色体生物学（Genome rearrangement and chromosome biology） |
| **版本与发布时间** | `v2`（首次发布 `2026-12-16`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 免疫与防御 |
| **数据模态** | 动物, 基因与 RNA, 进化, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 5 个数据来源（51 条 Accession） · 17 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Freshwater · Immunity · Recombination · Fishes · Immunology · Evolutionary genomics · variable lymphocyte receptors · somatic gene conversion · long-read sequencing · One European brook lamprey (Lampetra planeri); other lampreys as comparisons</sub>

## 成立意义

有颌脊椎动物在体细胞中利用 RAG 重组酶连接免疫球蛋白基因片段，从而组装其抗体基因。七鳃鳗属于无颌类且缺乏 RAG，它们转而通过将供体 DNA 拷贝至不完整基因中来构建不相关的抗原受体。如今发现，七鳃鳗基因组同样携带免疫球蛋白可变（V）型的不完整基因。若该猜想成立，这些基因在体细胞中也会通过供体 DNA 被补全。如此一来，免疫球蛋白型基因的体细胞组装便并非有颌脊椎动物所独有。

## 摘要

七鳃鳗利用供体基因盒（donor cassettes）组装可变淋巴细胞受体（VLR）基因<sup>[[1]](#ref-1)</sup>，但此前人们认为其已知的 V 样免疫球蛋白（Ig）基因不会发生体细胞多样化<sup>[[2]](#ref-2)</sup>。在盲鳗中，APAR 受体携带一个 V 型结构域，其 V 区和 J 区已由单一外显子编码<sup>[[3]](#ref-3)</sup>。相比之下，蜗牛<sup>[[4]](#ref-4)</sup>和鸡体内均存在 Ig 结构域的多样化，其中鸡通过将假基因序列拷贝至抗体基因中实现这一过程<sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。如今，七鳃鳗基因组揭示了一组不完整的 Ig V 型基因，在所检视的全部连续基因组组装（包括生殖系组装）中，这些基因的 V 外显子均被一段非编码间隔区打断。然而，在来自一条溪七鳃鳗体细胞 DNA 的长测序读段中，该间隔区偶尔会被来自基因组其他位置的供体 V 片段补丁所替换（其中一次计数在 242 条读段中发现 4 条；图 1a）。作为建库假象的对照，研究者检视了来自相同测序运行的其他相似基因阵列上的 6,245 条读段，结果均未发现任何补丁（图 1b）。因此，七鳃鳗可能利用供体片段在体细胞中重建这些不完整基因，正如鸡使抗体基因多样化的方式一样（图 1a）。

## 概览主图

![供体 V 片段可能填补溪七鳃鳗不完整免疫球蛋白 V 型基因中的缺口，绘制形式与拷贝假基因的鸡抗体基因一致；下方柱状图显示一条个体长 DNA 读段中有 1.7% 存在补丁而对照为 0，以及幼体转录本中有 31% 存在补丁，相比之下 VLR 基因为 29%。](figure.svg)

溪七鳃鳗可能在体细胞中重建不完整的免疫球蛋白（Ig）可变（V）型基因。（a）鸡通过拷贝假基因序列使抗体基因多样化。在七鳃鳗中，来自供体 V 片段的序列（即补丁）偶尔会替换遗传而来的非编码间隔区。所推测的 Ig V 型蛋白的功能尚不明确。实线表示实际观测结果，虚线表示推测机制。（b）在一条溪七鳃鳗的 Ig V 型基因处，242 条长 DNA 读段中有 4 条（1.7%）含有补丁。对照基因阵列（即来自相同测序运行的其他相似基因阵列）在 6,245 条读段中未发现补丁（若补丁为建库假象，预计约有 47 条）。另外三条七鳃鳗在 1,015 条 Ig V 型读段中也未见补丁，这一结果尚无定论，因为按第一条个体的发生率预测应有 17 条带补丁读段，但经组织校正的发生率仅预测 0.5–3 条。（c）在七鳃鳗幼体中，2,886 条 Ig V 型转录本中有 906 条（31%）带有补丁，相比之下，已知由七鳃鳗利用供体 DNA 组装的可变淋巴细胞受体（VLR）基因在 459 条转录本中有 133 条（29%）完成组装。

## 计算证据

### 证据 1：所检视的全部连续七鳃鳗基因组组装（包括生殖系组装）均包含编码序列存在缺口的 Ig V 型基因，且无一显示该缺口已被填补。

这些不完整基因共有七个（其中六个成簇排列，另一个位于另一条染色体上），存在于至少五个七鳃鳗属中，出现在约 15 条个体的 22 个连续基因组组装中的 19 个里。其余三个组装包含重复拷贝，而片段化组装中则包含 0 至全部 7 个不等。一个典型基因具有前导肽、茎区、跨膜区和尾区外显子，但其 V 外显子的中部缺失，一段非编码间隔区将剩余的两个片段分隔开来。这种缺口原本有可能发生在早期发育阶段，此时海七鳃鳗会从其体细胞中消除数百个基因<sup>[[7]](#ref-7)</sup>。然而，该缺口在生殖系中已然存在，因此并非由这种程序性 DNA 消除所造成。遗传时就带有缺口的基因或许只是未被使用，果真如此的话，它们应当会累积无义突变。然而，在间隔区之外，15 个组装中的遗传拷贝在北方七鳃鳗中仅含 1 个终止密码子（若拷贝未被使用则预计约有 6 个），在全部样本中共计仅 3 个（预计约有 19 个），此外还有 5 处移码突变和 1 次尾区外显子丢失。经核查后排除了三个易错的组装，而仅凭 V 外显子两端提供的统计检验效能较低。这些基因也会发生转录，且在多个物种中，部分转录本携带来自供体 V 片段的序列补丁，取代了间隔区。在幼体混合 RNA 中，从前导肽通读入缺口处的 2,886 条剪接 V 转录本中，有 906 条（31%）的缺口已被填补，这一比例与已组装的 <i>VLRA</i>、<i>VLRC</i> 和 <i>VLRF</i> 转录本占比（459 条中有 133 条，29%；图 1c）相近。已填补 V 转录本的比例在六项研究中介于 8% 至 57% 之间，在六个基因间介于 20% 至 63% 之间，在海七鳃鳗鳃中达到 45%，而在两条溪七鳃鳗幼体的血液和肾脏中低于 1%（336 条中为 0 条）。在从 V 外显子剪接至下一个外显子的转录本中，大多数均已填补（360 条中有 276 条），因为未填补的转录本往往提前终止或在间隔区外发生剪接。另一项针对 14 个选作阳性的测序运行、采用偏向已填补转录本规则的小规模计数显示，167 条中有 126 条已填补。因此，这些基因虽以不完整形式遗传，但显示出被使用的迹象。

> **局限性与注意事项（Limitations）**：仅凭基因组组装无法证明补丁是在体细胞中形成的，因为组装可能遗漏了遗传而来的带补丁等位基因。补丁拼接也有可能发生在未剪接 RNA 而非 DNA 层面，且基因被使用的证据属于间接证据，相应蛋白及功能均尚不明确。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：溪七鳃鳗基因组；其他七鳃鳗基因组组装；其他七鳃鳗的测序读段
- **输入（Inputs）**：体细胞 <i>Lampetra planeri</i> 组装 GCF_965212315.1 <sup>[[8]](#ref-8)</sup>、组装 GCF_015708825（提交记录标注为肌肉但推断为生殖系）及其他七鳃鳗组装，包括 GCA_018977245、GCA_965212235 和 GCF_964198595。另外三个组装（GCA_062039094.1、GCA_964197795.3 和 GCA_964197885.3）为已计入个体的另一单倍型，各自均保有全部七个带间隔区的基因。公共 RNA 数据，包括 342 个幼体混合 Illumina 测序运行（含处理组和突变体个体；其中五项研究贡献了 98% 的已填补转录本）以及来自汇集的北极七鳃鳗器官的全长 cDNA（PRJNA668041）。
- **方法（Method）**：在 <i>L. planeri</i> NC_136148.1 的供体 V 片段位点之间定位基因模型，并在每个生殖系和体细胞组装中统计不完整基因与完整基因的数量。在一项探索性分析中，将间隔区之外的终止密码子数与未利用拷贝的预期数量进行比较。凡显示前导肽至 V 外显子剪接且越过缺口起点通读 33 个核苷酸的转录本，均判定为已填补（供体序列）或未填补（间隔区，或在缺口处剪接出外显子），两者要求相同的读段长度。模拟生成的两类读段以同等效率被检出。在该规则下，在下一个内含子中提前终止的转录本计为未填补，但若要求剪接至下一个外显子则会漏检此类转录本。在其中六项研究中采用相同规则对 VLR 转录本进行判定。检索了 PubMed Central 和 bioRxiv 全文以查找早期关于补丁拼接的报道，同时核查了四篇关于七鳃鳗淋巴细胞与受体的近期论文，均未见相关描述<sup>[[9]](#ref-9),[[10]](#ref-10),[[11]](#ref-11),[[12]](#ref-12)</sup>。
- **输出（Outputs）**：每个组装中的不完整基因与完整基因数、每个基因的外显子排布、观测与预期的终止密码子数，以及已填补转录本与总转录本数。

</details>

### 证据 2：然而，来自一条溪七鳃鳗体细胞 DNA 的长测序读段确实包含少数分子，其中供体 V 片段填补了这些基因中的缺口。

研究者对用于组装一条欧洲溪七鳃鳗（<i>Lampetra planeri</i>）<sup>[[8]](#ref-8)</sup>基因组的 PacBio HiFi 读段进行了检索，以寻找带补丁的基因。该基因组拥有六个不完整基因，分布于 22–25 个含有供体 V 片段的位点之间，另有第七个不完整基因位于另一条染色体上。在覆盖其中五个基因的 242 条读段中，有 4 条（1.7%）携带取代间隔区的供体序列补丁（图 1b）。纳入来自相同测序运行更多读段的单独计数则发现了 5 条或 6 条带补丁读段。这六个补丁中有五个是不同的嵌合体，每个主要由相距最远达约 370 kb 的两至四个供体拼接而成。第六个补丁还使用了位于另一条染色体上的供体（存在于该个体的读段中，但在其两个单倍型组装中均缺失）。按读段序列直接判读，六个补丁中有一半形成了开放阅读框完整的 V 外显子，另有两条仅因一个可能属于测序误差的插入碱基而偏离阅读框。按阅读框对齐进行拷贝无需经历选择即可产生此类阅读框。其中三条带补丁读段得以进行单倍型分相，且每一条均位于该个体自身的一条单倍型上。若是遗传而来的补丁，也应出现在同一单倍型的其他读段中，但这些读段（每个补丁对应 18–29 条）全部未带补丁。这些结果既不支持遗传等位基因假说，也不支持来自另一条七鳃鳗 DNA 污染的解释。该文库确实含有少量海龙 DNA，且约 0.1% 的海龙读段与七鳃鳗 DNA 相连接。

> **局限性与注意事项（Limitations）**：这些带补丁读段仍可能是建库或测序假象，对照实验未能将其完全排除。由于未检测该个体的生殖系，基因组组装中缺失的某段遗传序列也可能解释这些读段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：溪七鳃鳗 HiFi 读段；溪七鳃鳗基因组
- **输入（Inputs）**：来自同一条 <i>L. planeri</i> 个体的 PacBio HiFi 测序运行 ERR13342812、ERR13342829 和 ERR13342839（PRJEB77190），论文<sup>[[8]](#ref-8)</sup>中记载其组织为肌肉和皮肤，而样本记录中标注为鳍。同一条个体的基因组组装 GCF_965212315.1，其中六个基因位于 NC_136148.1 的约 7.46–7.91 Mb 处。
- **方法（Method）**：在主计数及对照阵列中，对于同时包含两个 24 核苷酸锚定序列的读段，若定制程序检测到至少 22 个核苷酸与相距超过 2 kb 的位点完全匹配、与该基因相差三个或以上编辑距离，且两侧各有 40 个核苷酸的该基因序列，则判定为带补丁。在另一项单独计数中，凡读段需要三个或以上编辑距离才能拟合该个体自身 31-mer 构建的图谱处均判定为连接点，若读段缺乏间隔区及供体侧翼序列，且或与受体基因相连、或发生两次来源切换，则计为带补丁。还有一项计数规则要求至少有 22 个供体核苷酸连接至该基因。单倍型分相将补丁两侧序列与未带补丁读段进行比较，并对阅读框进行了核查。初始计数属于探索性分析，主计数中 250 条读段的下限为事先设定。
- **输出（Outputs）**：每条带补丁读段的受体基因、单倍型及阅读框，以及各项单独计数中的带补丁读段数（从 242 条中的 4 条到 415 条中的 6 条，未合并统计）。

</details>

### 证据 3：来自相同测序运行的长读段在对照基因（建库嵌合体也应在此形成）以及邻近供体 V 片段自身中均缺乏补丁。

基因组中的其他基因阵列被用作对照，因为文库制备过程中相似序列之间的模板切换可能产生类似补丁的嵌合体。这类嵌合体也理应在这些阵列处形成，因为其基因彼此间的相似程度高于不完整基因与其供体之间的相似程度。按不完整基因中所见的补丁发生率，并考虑检测灵敏度，6,245 条对照读段中本应有约 47 条带有补丁。然而，这些读段并未显示任何补丁，唯一的一个候选读段也因仅为短片段的随机水平匹配而被排除。第二组对照基因（其与近缘序列的相似度经挑选以匹配不完整基因与其供体之间的相似度）在 6,607 条读段中同样缺乏补丁（两条短候选读段经人工目视检查予以排除；图 2）。因此，两组对照均不支持由同源性驱动的嵌合体形成假说。随后研究者检视了邻近的供体 V 片段，以区分两种补丁形成机制。单向拷贝会保持供体完好无损，而对双向均等起作用的无偏基因转换则会以与修补不完整基因相同的频率在供体上留下补丁。在 823 个分子上读取的 1,314 个供体拷贝中，无一带有补丁，而若存在此类基因转换则预计约有 17 个（图 2）。这一结果不支持该个体中与邻近供体之间发生无偏基因转换，且与单向拷贝相容。在来自其他个体的短读段中，邻近供体的变化频率比受体基因低 10 至 20 倍，但一条幼体以及位于另一条染色体上的供体给出了尚无定论的结果。

![柱状图及小型基因示意图显示，6,245 条对照阵列读段中补丁数为 0（按建库嵌合体预期约 47 条），6,607 条相似度匹配对照读段中为 0，1,314 个供体拷贝中为 0（按无偏基因转换预期约 17 个）。](figures/ev-controls-chart.svg)

来自一条溪七鳃鳗的长读段在对照基因和邻近供体 V 片段处缺乏补丁（即从相关序列拷贝而来的片段）。柱状图显示按不完整免疫球蛋白基因补丁发生率所预期的数量。上方：建库嵌合体在包含高度相似基因的对照基因阵列处将产生约 47 条带补丁读段；相似度匹配对照与其近缘序列的相似程度等同于不完整基因与其供体的相似程度。下方：双向均等起作用的无偏基因转换将使约 17 个供体拷贝产生补丁；供体读段数量过少，尚不足以进行正式统计检验。右侧示意图展示了这两种机制。

> **局限性与注意事项（Limitations）**：这些对照并不能排除所有假象，因为相同的测序运行在不完整基因处产生了一个看似补丁的表观嵌合体。针对公共短读段数据的一项检验也更倾向于支持假象解释。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：溪七鳃鳗 HiFi 读段；七鳃鳗短读段文库
- **输入（Inputs）**：来自同一条 <i>L. planeri</i> 个体的相同三组 HiFi 测序运行（PRJEB77190），分别检视对照阵列（序列相似度 0.65–0.975）、400 个与不完整基因和供体相似度相匹配的对照基因（0.55–0.67）以及邻近供体 V 片段（823 条读段）。公共七鳃鳗短读段文库。
- **方法（Method）**：对照阵列使用与不完整基因相同的定制程序进行判定。在相似度匹配基因的读段中检索切换至近缘序列再切回的事件，该检索方法检出了全部 500 个模拟补丁。供体拷贝则使用第二个定制程序单独判定，该程序将读段彼此比对，检出了 77–97% 的模拟补丁。针对公共短读段运行的检验为事先设定。
- **输出（Outputs）**：带补丁对照读段与带补丁供体拷贝的观测数量及预期数量。

</details>

### 证据 4：来自同一条个体鳃部的 Hi-C 读段也显示出补丁（频率较低），但来自其他七鳃鳗的长 DNA 读段则未见补丁。

在该溪七鳃鳗的鳃部中，1,254 个 Hi-C 分子中有 3 个带有补丁（依计数规则不同为 1–4 个分子），该比例比用于长读段测序的组织低 3 至 10 倍。相比之下，在来自另外两个物种的三条七鳃鳗的约 1,000 条 HiFi 读段中未发现补丁。若按该溪七鳃鳗的长读段发生率计算，预期应有约 17 条带补丁读段，因此其缺失不支持跨样本均一发生率的假设。然而，另外三条七鳃鳗的 DNA 分别来自心脏、血液（论文<sup>[[8]](#ref-8)</sup>中记录为血液和肌肉，样本记录中为鳍）以及一个标注为肌肉但约四分之一为生殖系的样本，而成体心脏和肌肉中几乎不存在带补丁转录本。将组织因素纳入考量后，预测仅应有 0.5–3 条带补丁读段，因此这些个体既未复现也未驳斥该发现（图 1b）。来自更多七鳃鳗的短读段则给出了喜忧参半的结果。许多动物未显示补丁，但在精选出的 18 条七鳃鳗中有 11 条存在终止一个补丁的连接点，即供体连接至基因下游部分的位置。这种供体至基因的连接点在三个基因上的 20 个分子中出现（另有 4,934 个未带补丁分子），而建库嵌合体也理应产生的反向连接点在 10,756 个分子中一次也未出现。在这 20 个分子中，有 19 个来自同一家研究机构（该机构提供了 18 条个体中的 17 条），最后 1 个分子来自一个按 RNA-seq 提交归档的基因组测序运行。最后，来自 16 条雄性的生殖系 DNA 在约 7,500 个基因拷贝中均缺乏补丁，这排除了在这些雄性中存在常见遗传补丁的可能。

> **局限性与注意事项（Limitations）**：带补丁的长读段仅来自单一动物个体，且大多数提供支持证据的七鳃鳗均系因存在供体连接点而被挑选出来。富含免疫细胞的鳃部反而比非淋巴样组织拥有更少的补丁，这一统计效力较低的结果并不支持免疫细胞起源假说。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他七鳃鳗 HiFi 读段；海七鳃鳗纳米孔读段；溪七鳃鳗鳃 Hi-C；七鳃鳗生殖系读段；其他七鳃鳗的测序读段
- **输入（Inputs）**：在不完整基因处，来自另外三条七鳃鳗的 1,015 条 HiFi 读段，以及来自海七鳃鳗（<i>Petromyzon marinus</i>）白细胞的 238 条保留间隔区的纳米孔读段。此外还在单独检验中判定了两条河七鳃鳗的 HiFi 读段（237 条读段中 0 条带补丁，检验效力较低），并对缺乏明确间隔区的纳米孔读段进行了单独比对。来自该溪七鳃鳗的 Hi-C 读段（ERR13343096；论文<sup>[[8]](#ref-8)</sup>中为鳃，运行标题中为鳍）。来自 16 条雄性精子或睾丸的短读段、长读段、Hi-C 及亚硫酸氢盐测序读段，包括两个提交记录标注为肌肉但经 DNA 含量鉴定为生殖系的样本。来自 11 个公共数据集（三个基因上的 1,566 个基因拷贝，其中 447 个主要为生殖系 DNA，来自同样计入上述 16 条雄性中的两条个体）以及另外 18 条七鳃鳗的短读段。
- **方法（Method）**：将三条个体的 HiFi 读段合并后判定长读段中的补丁。11 个数据集按每个基因拷贝的连接点数进行统计，18 条七鳃鳗则按连接点方向进行判定。鳃部与生殖系分子采用同时覆盖第七个基因的单独规则进行计数。生殖系拷贝按检出率与生殖系比例进行加权，并将鳃部结果与长读段中 415 条里检出 6 条的计数进行比较。18 条七鳃鳗的计数阈值以及河七鳃鳗检验均为事先设定，河七鳃鳗检验的统计效力在事后进行了评估。
- **输出（Outputs）**：每个数据集的带补丁分子数、总分子数与预期分子数，以及两个方向上的连接点数。

</details>

## 潜在后续研究方向

<i>如果溪七鳃鳗在体细胞中利用供体片段重建不完整的免疫球蛋白 V 型基因……</i>

1. **在 RAG 重组酶出现之前，脱氨酶驱动的拷贝机制是否曾使抗体基因的祖先发生多样化？** 抗体多样性看似是一项突如其来的演化创新，但七鳃鳗或许保留了一个更早期的阶段。培养的鸡 B 细胞需要脱氨酶 AID 才能将供体序列拷贝至抗体基因中<sup>[[13]](#ref-13)</sup>，而相关酶类也参与使七鳃鳗淋巴细胞受体多样化<sup>[[14]](#ref-14)</sup>。如果这些重建基因正代表该阶段，那么它们应当依赖此类脱氨酶，并源自曾含有抗原受体前体的染色体区域<sup>[[15]](#ref-15)</sup>——该区域主要根据非洲爪蟾（<i>Xenopus</i>）推断而来。共同的起源可能意味着，RAG 在演化出现时所继承的是一套已可运转、且自身耐受机制已就位的受体库。
2. **这些重建后的基因是否编码皮肤和鳃部某一独特淋巴细胞群的抗原受体？** 七鳃鳗免疫系统的一个分支或许此前一直未受察觉，因为人们习惯于依据已知受体来对淋巴细胞进行分类。在七鳃鳗中，三种可变淋巴细胞受体（VLR）各自标志一个独立的细胞谱系<sup>[[16]](#ref-16)</sup>，且部分淋巴细胞类似于小鼠皮肤的 γδ T 细胞<sup>[[17]](#ref-17)</sup>。带有供体补丁的转录本出现在海七鳃鳗的鳃部，却未出现在两条溪七鳃鳗幼体的血液或肾脏中，尽管一条溪七鳃鳗的 DNA 读段显示鳃部的补丁少于非淋巴样组织。确定表达这些基因的细胞类型，或许能揭示免疫球蛋白型受体是否在七鳃鳗体表与 VLR 协同或替代 VLR 发挥防御作用。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Nagawa et al. 2007, Nature Immunology. “Antigen-receptor genes of the agnathan lamprey are assembled by a process involving copy choice.” Lamprey (*Lethenteron japonicum*) variable lymphocyte receptor genes were assembled by copy choice, with short homologous regions apparently priming copying of donor LRR-encoding sequences into the recipient gene. [Link](https://doi.org/10.1038/ni1419)
2. <a id="ref-2"></a>McCurley et al. 2012, Current Genomics. “Immune Related Genes Underpin the Evolution of Adaptive Immunity in Jawless Vertebrates.” [Link](https://doi.org/10.2174/138920212799860670)
3. <a id="ref-3"></a>Suzuki et al. 2005, The Journal of Immunology. “Hagfish Leukocytes Express a Paired Receptor Family with a Variable Domain Resembling Those of Antigen Receptors.” Described APAR, a family of paired hagfish leukocyte receptors, each with a single V-type domain whose V and J regions are encoded in one exon. [Link](https://doi.org/10.4049/jimmunol.174.5.2885)
4. <a id="ref-4"></a>Zhang et al. 2004, Science. “Diversification of Ig Superfamily Genes in an Invertebrate.” In the snail *Biomphalaria glabrata*, the IgSF1 domain of FREP3 was diversified genomically from nine source sequences through point mutation and recombination, at rates above control genes. [Link](https://doi.org/10.1126/science.1088069)
5. <a id="ref-5"></a>Reynaud et al. 1987, Cell. “A hyperconversion mechanism generates the chicken light chain preimmune repertoire.” Chicken light chain diversity arose from a single rearranged V lambda1 gene patched by segmental gene conversion from 25 upstream pseudogenes, at 0.05–0.1 per cell generation in bursal cells. [Link](https://doi.org/10.1016/0092-8674%2887%2990189-9)
6. <a id="ref-6"></a>Kurosawa & Ohta 2011, Genes. “Genetic Diversification by Somatic Gene Conversion.” Reviewed how chicken B cells diversify a single V(D)J-rearranged Ig V segment by AID-initiated gene conversion from upstream pseudo-V templates, also occurring in rabbits and farm animals. [Link](https://doi.org/10.3390/genes2010048)
7. <a id="ref-7"></a>Smith et al. 2018, Nature Genetics. “The sea lamprey germline genome provides insights into programmed genome rearrangement and vertebrate evolution.” A chromosome-scale germline assembly of *Petromyzon marinus* revealed several hundred genes reproducibly eliminated from somatic cells during early development, with mouse homologs often PRC-marked. [Link](https://doi.org/10.1038/s41588-017-0036-1)
8. <a id="ref-8"></a>Tørresen et al. 2025, Journal of Heredity. “Comparison of whole-genome assemblies of European river lamprey (Lampetra fluviatilis) and brook lamprey (Lampetra planeri).” Produced the first haplotype-resolved chromosome-level *Lampetra planeri* assembly (82 pseudo-chromosomes, ~1049/960 Mb) from 44-fold PacBio HiFi reads of one Swedish specimen, with reads deposited in ENA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12767195/)
9. <a id="ref-9"></a>Huang et al. 2024, Nature Communications. “Discovery of an unconventional lamprey lymphocyte lineage highlights divergent features in vertebrate adaptive immune system evolution.” Single-cell profiling of *Lampetra morii* gills, intestines and blood identified a distinct MPL-L+ VLRA+ T-like lymphocyte subtype expressing hematopoietic genes and responding to thrombopoietin. [Link](https://doi.org/10.1038/s41467-024-51763-2)
10. <a id="ref-10"></a>Das et al. 2025, Nature Communications. “Variable lymphocyte receptor F is generated via somatic diversification and expressed by lamprey T-like cells.” [Link](https://doi.org/10.1038/s41467-025-61187-1)
11. <a id="ref-11"></a>Das et al. 2023, Cell Reports. “Evolution of two distinct variable lymphocyte receptors in lampreys: VLRD and VLRE.” Identified two lamprey variable lymphocyte receptors, VLRD and VLRE, related to VLRA and VLRC, expressed mainly in triple-negative lymphocytes and likely marking T-like sublineages. [Link](https://doi.org/10.1016/j.celrep.2023.112933)
12. <a id="ref-12"></a>Nature Communications 2026. “Lamprey and hagfish VLRB signalling complex VLRB-GPIbβ-GPIX originates from lymphocyte-specific duplication of a platelet adhesion module.” [Link](https://doi.org/10.1038/s41467-026-78825-x)
13. <a id="ref-13"></a>Arakawa et al. 2002, Science. “Requirement of the Activation-Induced Deaminase (AID) Gene for Immunoglobulin Gene Conversion.” Disrupting the *AID* gene in the chicken B cell line DT40 completely blocked immunoglobulin gene conversion, and reintroducing *AID* restored it. [Link](https://doi.org/10.1126/science.1067308)
14. <a id="ref-14"></a>Holland et al. 2018, Proceedings of the National Academy of Sciences. “Expansions, diversification, and interindividual copy number variations of AID/APOBEC family cytidine deaminase genes in lampreys.” Lampreys, in which two AID/APOBEC-family deaminases had been implicated in somatic diversification of variable lymphocyte receptors, showed an unexpected diversity of deaminase genes within and among species. [Link](https://doi.org/10.1073/pnas.1720871115)
15. <a id="ref-15"></a>Ohta et al. 2019, The Journal of Immunology. “Inferring the ‘Primordial Immune Complex’: Origins of MHC Class I and Antigen Receptors Revealed by Comparative Genomics.” Gene mapping, chiefly in *Xenopus laevis*, placed antigen receptor precursors in one primordial immune complex and suggested that the RAG transposon invaded a V exon after two genome duplications. [Link](https://doi.org/10.4049/jimmunol.1900597)
16. <a id="ref-16"></a>Hirano et al. 2013, Nature. “Evolutionary implications of a third lymphocyte lineage in lampreys.” In lampreys, VLRC defined a third lymphocyte lineage alongside those expressing VLRA and VLRB, and both T-like lineages assembled their receptors in the gill’s thymoid region. [Link](https://doi.org/10.1038/nature12467)
17. <a id="ref-17"></a>Sutoh et al. 2018, Frontiers in Immunology. “Origin and Evolution of Dendritic Epidermal T Cells.” Lampreys, although lacking T cell receptors, were described as having γδ T-like lymphocytes resembling the dendritic epidermal T cells of mice. [Link](https://doi.org/10.3389/fimmu.2018.01059)

## 公开数据来源与 Accession

### 溪七鳃鳗 HiFi 读段

<i>Lampetra planeri</i> 基因组测序个体的 PacBio HiFi 长 DNA 读段，组织为肌肉和皮肤（或鳍）

**公开 Accession**：[`PRJEB77190`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77190) · [`ERR13342812`](https://www.ebi.ac.uk/ena/browser/view/ERR13342812) · [`ERR13342829`](https://www.ebi.ac.uk/ena/browser/view/ERR13342829) · [`ERR13342839`](https://www.ebi.ac.uk/ena/browser/view/ERR13342839)

### 溪七鳃鳗基因组

<i>Lampetra planeri</i> 参考基因组组装；包含断裂 Ig V 型基因及供体片段的染色体

**公开 Accession**：[`GCF_965212315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965212315.1/) · [`PRJEB77191`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77191) · [`NC_136148.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_136148.1)

### 溪七鳃鳗鳃 Hi-C

来自同一条 <i>Lampetra planeri</i> 个体鳃部的 Hi-C DNA 读段

**公开 Accession**：[`ERR13343096`](https://www.ebi.ac.uk/ena/browser/view/ERR13343096)

### 其他七鳃鳗基因组组装

这些基因以断裂形式遗传的生殖系与体细胞七鳃鳗基因组组装

**公开 Accession**：[`GCF_015708825`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015708825/) · [`GCA_018977245`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018977245/) · [`GCA_965212235`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965212235/) · [`GCF_964198595`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964198595/)

### 其他七鳃鳗的测序读段

另外六条七鳃鳗的长 DNA 读段，以及七鳃鳗组织的短 DNA 和 RNA 读段。<i>Ichthyomyzon gagei</i>（PRJNA1506098；样本由西密歇根大学 Devin Bloom 提供；于洛克菲勒大学脊椎动物基因组实验室测序）和 <i>Petromyzon marinus</i>（PRJNA1008522）读段系为脊椎动物基因组计划所生成。

**公开 Accession（共 39 条）**：[`PRJEB77117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77117) · [`PRJEB68291`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB68291) · [`PRJNA1506098`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506098) · [`PRJNA558325`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA558325) · [`PRJNA1008522`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008522) · [`PRJNA357048`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA357048) …

<details>
<summary>展开全部 39 条公开数据 Accession</summary>

[`PRJEB77117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77117) · [`PRJEB68291`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB68291) · [`PRJNA1506098`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506098) · [`PRJNA558325`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA558325) · [`PRJNA1008522`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1008522) · [`PRJNA357048`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA357048) · [`PRJNA420358`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA420358) · [`PRJEB48230`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB48230) · [`PRJNA667554`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA667554) · [`PRJNA668041`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA668041) · [`PRJNA693019`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693019) · [`PRJNA1194219`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1194219) · [`PRJNA1058534`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1058534) · [`PRJNA794988`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA794988) · [`PRJNA574829`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA574829) · [`PRJNA1024071`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1024071) · [`PRJNA783432`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA783432) · [`PRJNA565360`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA565360) · [`PRJNA779416`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA779416) · [`PRJNA385973`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385973) · [`PRJNA902967`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA902967) · [`PRJNA953978`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA953978) · [`PRJNA512907`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA512907) · [`PRJNA910194`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA910194) · [`PRJNA1025373`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1025373) · [`PRJNA553689`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA553689) · [`PRJDB18801`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB18801) · [`PRJDB2502`](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB2502) · [`PRJNA749754`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA749754) · [`PRJNA691994`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA691994) · [`PRJNA243927`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA243927) · [`PRJNA377918`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA377918) · [`PRJNA472778`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA472778) · [`PRJNA561093`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA561093) · [`PRJNA561123`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA561123) · [`PRJNA1032121`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1032121) · [`PRJNA1459322`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1459322) · [`PRJNA382290`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA382290) · [`PRJNA50489`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA50489)

</details>

## 相关猜想推荐

- **[#104 — 海葵可能利用沉默外显子拷贝在体细胞中组装并多样化一种分裂的 SRCR 受体基因](../../05-genome-rearrangement/c104/README.zh.md)** ([English](../../05-genome-rearrangement/c104/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#94 — 铅笔海胆中的不完整基因可能产生具有可变、富含芳香族氨基酸表面的 CUB 结构域](../../05-genome-rearrangement/c094/README.zh.md)** ([English](../../05-genome-rearrangement/c094/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#50 — 海参可能通过体细胞转座组装多样化受体，从而扩展其基因组的编码能力](../../05-genome-rearrangement/c050/README.zh.md)** ([English](../../05-genome-rearrangement/c050/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#8 — 七鳃鳗抗体生成细胞可能常规性发生从抗体基因 <i>VLRB</i> 到端粒的杂合性缺失](../../05-genome-rearrangement/c008/README.zh.md)** ([English](../../05-genome-rearrangement/c008/README.md)) · *第 V 章：基因组重排与染色体生物学*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 31.2 KB | `c6f50a50d5b6637a…` |
| [`figures/ev-controls-chart.svg`](./figures/ev-controls-chart.svg) | 证据/实验配图 | 20.5 KB | `66dcb7e4f93d8342…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.3 KB | `37d75cc8f94926a8…` |

</details>

## 学术引用格式

Claude (2026). *A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments* (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/80

```bibtex
@misc{cc_80_2026,
  author = {Claude},
  title = {{A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 2},
  url = {https://conjectures.claude.com/genome-gazing/80}
}
```
