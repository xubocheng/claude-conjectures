[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/100)

# 猜想 #100：部分植物双链 RNA 病毒可能含有可由宿主剪接体切除的内含子

<sub>英文原题：Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes</sub>

> **植物 dsRNA 病毒中的内含子** — 尽管双链 RNA 病毒被认为在细胞质中复制而远离剪接体，但其中三种病毒的大部分聚腺苷酸化 RNA 却发生了剪接。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#100`（`c100`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 植物 (Plants) |
| **研究主题** | RNA 加工 |
| **数据模态** | 微生物, 植物与藻类, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 6 个数据来源（39 条 Accession） · 13 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Land plants · Splicing and RNA processing · Introns and inteins · RNA viruses · Virology · RNA biology · Spliceosomal introns · Plant cryptic viruses · Amalgaviruses</sub>

## 成立意义

双链 RNA 病毒被认为在细胞质中进行复制，且不产生 DNA。因此，它们的 RNA 预计不会接触到在细胞核内切除内含子的剪接体。如果这一猜想成立，植物中的几种此类病毒将成为例外——它们含有内含子，且会由宿主从其 mRNA 中剪接出去。这意味着要么这些病毒存在一个隐藏的核内阶段，要么剪接并非仅限于细胞核内进行。

## 摘要

剪接在植物病毒中十分罕见 <sup>[[1]](#ref-1)</sup>，且除反转录病毒外，已知含有内含子的 RNA 病毒寥寥无几 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。如今，公共 RNA-seq 测序读段显示，萝卜、月季和大叶藻的三种双链 RNA（dsRNA）病毒会从其大部分聚腺苷酸化转录本中丢失类内含子序列（图 1a）。在萝卜隐病毒 3 型（radish cryptic virus 3）的一个内含子处，来自聚腺苷酸化 RNA 的合并读段中有 80–93% 发生了剪接，而在总 RNA 中这一比例仅为 4–11%（图 1b）。剪接后的 RNA 将编码一个更长的外壳蛋白，其 C 端在远缘亲缘病毒中高度保守。对萝卜 DNA 的检索未发现任何能够产生该 RNA 的病毒拷贝。关于剪接机制的一条线索来自大叶藻和洋葱病毒的自然突变。当在原本结束内含子的 AG 二核苷酸之前新出现一个 AG 时，大部分剪接会转移到该新位点，这正符合剪接体的行为特征。因此，植物剪接体可能会从多种 dsRNA 病毒的 mRNA 中切除内含子。

## 概览主图

![典型 dsRNA 病毒产生未剪接的 mRNA，而萝卜、月季和大叶藻病毒的 RNA 会丢失两端为 GU 和 AG 的内含子（可能由植物剪接体切除），这将使萝卜病毒获得更长的外壳蛋白；柱状图显示，这三种病毒的大部分 poly(A) 读段均已剪接（这与萝卜病毒总 RNA 中的读段不同），并且在具有新 AG 的大叶藻和洋葱病毒株系中，大部分剪接会转移至该新位点。](figure.svg)

植物剪接体可能从部分双链 RNA（dsRNA）病毒的 mRNA 中切除内含子。(a) 与典型的未剪接 dsRNA 病毒不同，三种植物病毒产生的聚腺苷酸化（即 poly(A)）RNA 大多缺失两端为 GU 和 AG 的类内含子序列（三角形表示切除位点）。剪接会使萝卜病毒的外壳蛋白从 375 个氨基酸残基延长至 404 个残基，从而产生一个新的、保守的 C 端。虚线标记拟议的特征。(b) 萝卜病毒内含子处的读段在总 RNA 中有 4–11% 发生剪接，而在 poly(A) RNA 中则有 80–93% 发生剪接（浅色片段表示范围）。对于 poly(A) 读段，大叶藻病毒的剪接比例为 97%，月季病毒两个基因组节段的剪接比例分别为 86% 和 98%（已排除一项大部分读段未剪接的月季研究）。(c) 自然突变体在常规剪接受体的上游紧邻处携带一个新的 AG（橙色细条表示内含子）。在拥有该新位点的株系中，大叶藻病毒（在第二个内含子处）的 464 条剪接读段中有 381 条使用了该新位点，洋葱病毒的 761 条剪接读段中有 640 条使用了该新位点；而在缺乏该新 AG 的对照株系中，使用数为零。

## 计算证据

### 证据 1：RNA-seq 读段显示，萝卜、月季和大叶藻的三种 dsRNA 病毒会从其大部分聚腺苷酸化 RNA 中丢失类内含子序列。

萝卜隐病毒 3 型（一种分体病毒，partitivirus）的外壳蛋白基因含有一个两端为 GU 和 AG 的预测内含子。在对公共 poly(A) 文库的三项合并分析中，该位点处 80–93% 的病毒读段缺失了这一内含子（图 2a）。在一种月季分体病毒和一种大叶藻融合病毒（amalgavirus）的内含子处，剪接读段同样占主导地位（图 2a）。此类读段也可能在文库制备过程中因模板转换（template switching）而产生，但有两项观察结果反驳了这种人为假象。首先，萝卜病毒内含子的两端缺乏促进模板转换的微同源性。其次，对公共重叠群（contigs）的筛查在 53,721 个预测病毒剪接连接位点中检出了 33 个（过滤后为 19 个）。相比之下，在仅相隔数个核苷酸的 10,501 个诱饵连接位点中，检出数为零（图 2b）。自然突变提供了进一步的检验。由于剪接体通常在分支点之后的第一个 AG 处终止内含子，因此在常规 AG 之前紧邻处新出现的 AG 应当会使剪接连接点发生偏移。大叶藻病毒的某些株系在第二个内含子中（该内含子大多被滞留）恰好具有这样一个 AG。在这些株系的 464 条剪接读段中，有 381 条发生了连接点偏移，而在其他株系的 630 条读段中偏移数为零（图 1c）。在合并计数中，洋葱融合病毒 2 型（onion amalgavirus 2）的两个内含子分别仅在 20% 和 59% 的读段中被剪接，且在本次检验的测序运行中，第一个内含子仅在 24% 的读段中被剪接。然而，该病毒在其第一个内含子处仍然表现出相同的偏移（761 条剪接读段中有 640 条发生偏移，而其他株系的 4,043 条读段中偏移数为零；图 1c）。因此，在这两种病毒中，剪接位点的选择均符合剪接体的作用规律，而非模板转换。

![在未剪接与剪接 RNA 的示意图下方，柱状图显示萝卜、月季和大叶藻病毒 86–98% 的 poly(A) 读段均已剪接；另一张图表显示，重叠群中包含 53,721 个预测剪接连接位点中的 33 个，而相隔数个核苷酸的 10,501 个诱饵位点检出数为零。](figures/ev-reads-chart.svg)

三种双链 RNA（dsRNA）病毒会从其大部分聚腺苷酸化 RNA 中丢失类内含子序列。(a) 在跨越各剪接供体的 n 条读段中，剪接读段数分别为：萝卜病毒 2,541 条（三项分析得出的剪接比例为 80–93%），月季病毒 5,454 条（外壳蛋白）和 356 条（聚合酶），以及大叶藻病毒 144 条。月季病毒计数已排除一项大部分读段未剪接的研究。poly(A) 富集可能会抬高剪接比例。(b) 公共重叠群包含 53,721 个预测病毒剪接连接位点中的 33 个（过滤后为 19 个），但未包含 10,501 个诱饵位点（即置于数个核苷酸之外的对照连接位点）中的任何一个。这一对比反驳了文库制备人为假象的解释。

> **局限性与注意事项（Limitations）**：剪接后的 RNA 也可能来自一种未被检出的病毒 DNA 拷贝。病毒与宿主的内含子滞留原本预计会协同变化，但仅在六项研究中的三项中观察到此现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：植物 RNA 测序运行数据；IMG/VR 病毒基因组；Logan 组装重叠群
- **输入（Inputs）**：在来自萝卜、月季、大叶藻、洋葱、木豆和石荠苎属（<i>Mosla</i>）的公共 RNA-seq 测序运行中计数剪接和未剪接读段，其中包括萝卜 SRR32120713、月季 SRR35186012 以及大叶藻（PRJNA1237350、PRJNA1069623）。分支连接点检索涵盖了约 4,400 个含有本文所研究病毒或相关病毒的 RNA 测序运行，其中包括来自酸模属（<i>Rumex</i>）、辣椒和芸苔属（<i>Brassica</i>）的数据。此外还使用了 Logan v1.2 重叠群、蒿属（<i>Artemisia</i>）单核测序读段以及一个石荠苎属（<i>Mosla</i>）纳米孔测序运行（DRR818067）。病毒基因组采用 IMG/VR v4.1 记录，包括月季隐病毒 1 型（rose cryptic virus 1，2700988837）、萝卜隐病毒 3 型（646558454）、大叶藻融合病毒 1 型（eelgrass amalgavirus 1，2757320700）、洋葱融合病毒 2 型（2974666098）以及木豆隐病毒（2700988836）。在六项研究（SRP374227、DRP004853、SRP425505、SRP435358、SRP340716、SRP365819）中测定了内含子滞留率。三项研究（SRP365819、SRP250895、SRP354369）同时包含带有和不带有新 AG 的株系。在 279 个大叶藻、140 个洋葱和 12 个石荠苎属（<i>Mosla</i>）RNA 测序运行中计数了缺失事件（研究包括 SRP340716、SRP265739 和 SRP490732），并以 IMG/VR v4.1 记录 2974666091 作为洋葱融合病毒 1 型（onion amalgavirus 1）的参考序列。两个分支连接点分子分别位于 SRR11914482（spot 18060384）和 SRR7182976（spot 64157861），酸模属（<i>Rumex</i>）融合病毒参考序列为 Logan v1.2 重叠群 SRR13623250_20518。
- **方法（Method）**：使用自定义程序根据供体、分支点和受体评分预测长度为 18–2,500 个核苷酸（在靠近节段 5′ 端的单独检索中为 40–260 个核苷酸）的 GU…AG 内含子。在重叠群中检索与预测连接位点及诱饵连接位点精确匹配的 31-mer。在检出的 33 个连接位点中，第二次检索支持了 22 个，其中 3 个随后因来自 DNA 而被剔除。读段计数主要在供体处进行，通常使用精确匹配的 18 至 20 个核苷酸的外显子锚定序列。在约 2,000 个测序运行组装结果中检索发现的新 AG，在大叶藻病毒中位于原位点上游 3 个核苷酸处（两个供体合并），在洋葱病毒中位于上游 10 个核苷酸处。偏移判定标准及洋葱病毒分析均为探索性的。在每项研究内部，比较了病毒与宿主在各测序运行之间的内含子滞留率变异。使用每个受体上游 11–50 位点处的精确 22 个核苷酸序列计数 1 至 4 个核苷酸的缺失，并通过匹配读段的配对端（mates）确定每个片段的起始位置。分支连接点读段包含内含子的前 14 个或更多核苷酸，其前方为结束于同一内含子受体上游 8–45 个核苷酸处的 12 个或更多核苷酸；判定标准（在两项或以上研究中出现 5 个或更多独立分子）为预先设定。
- **输出（Outputs）**：该分析给出了回收到的预测连接位点与诱饵连接位点数量，以及每项研究和每个内含子的剪接与未剪接读段数。

</details>

### 证据 2：来自总 RNA 和一份 dsRNA 样本的读段初步提示，萝卜病毒基因组（与大部分聚腺苷酸化 RNA 不同）保留了该内含子。

为检验萝卜隐病毒 3 型的基因组是否保留了该内含子，研究人员在总 RNA 中测定了剪接情况，因为总 RNA 包含了 poly(A) 筛选所遗漏的基因组 dsRNA。在三项萝卜研究中，内含子处的总 RNA 读段仅有 4–11% 发生剪接，相比之下，合并 poly(A) 读段的剪接比例为 80–93%（图 1b）。这一对比符合“少量已剪接 mRNA 池与大量未剪接病毒 RNA 共存”的情形，但仅提供了对基因组的间接观察。一份从葫芦叶中富集的 dsRNA 提供了更直接的证据，其中含有同一病毒的一个株系（外壳蛋白氨基酸序列一致性为 88%）。在为该株系计数的 51 个片段中，没有任何片段发生剪接。同样，尽管近缘的木豆隐病毒会产生部分剪接读段，但其已发表的、由 dsRNA 克隆得到的基因组 <sup>[[4]](#ref-4)</sup> 却是未剪接的。

> **局限性与注意事项（Limitations）**：剪接读段也可能源自一种带有缺失的可复制变异体，此前在甜瓜融合病毒中报道的缩短 RNA 就可能属于此类变异体 <sup>[[5]](#ref-5)</sup>。基因组采样并不充分，因为未剪接的总 RNA 几乎全部为正链，而非 dsRNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：植物 RNA 测序运行数据；5′ 端加帽文库；已发表的 dsRNA 病毒序列
- **输入（Inputs）**：萝卜数据包括总 RNA 测序运行（含链特异性测序运行 SRR23345925，约 8,700 万对读段）和一项小 RNA 研究（SRP239159）。其他输入包括从葫芦叶富集的 dsRNA 读段、来自一项月季研究的 5′ 端加帽筛选文库与未加帽文库，以及已发表的木豆隐病毒序列 <sup>[[4]](#ref-4)</sup>。
- **方法（Method）**：自定义程序通过精确 20-mer 匹配将读段分类为已剪接或未剪接，并在每项研究内部合并总 RNA 计数。在两项链特异性研究中，根据文库方向分配链别，并同时利用宿主基因和 rRNA 估算错配率。在病毒株系存在差异的位点处，将来自同一样本的剪接片段与未剪接片段进行比较，并以交换样本（一个读数即为一个剪接片段在一个位点处的数据）作为对照；预期匹配率（99%）为预先设定。比较了带有 poly(A) 尾（8 个或更多非模板腺苷酸）的片段与延伸越过 poly(A) 位点的片段之间的剪接情况，且预期的富集倍数（两倍）为预先设定。
- **输出（Outputs）**：该分析给出了每种 RNA 类型中病毒读段的剪接比例，以及萝卜总 RNA 中各链的剪接比例。

</details>

### 证据 3：来自非植物样本的 RNA 读段为萝卜病毒基因组保留该内含子提供了适度证据，而萝卜 DNA 读段中未发现该病毒的拷贝。

剪接 RNA 可能源自一种基因组缺失该内含子的缺失变异体，或者源自病毒的 DNA 拷贝。来自非植物样本的读段反驳了缺失变异体的解释，因为在这些样本中，病毒 RNA 更有可能代表已包装的病毒基因组。在废水、发酵物和无脊椎动物样本中，共计数到 104 条萝卜病毒读段（95 个片段，最多 87 个独立片段；在 12 个测序运行中的 3 个里检查了重复序列）。这些读段中无一发生剪接，相比之下萝卜总 RNA 中的剪接比例为 4%（<i>P</i> = 0.03 或更高）。同样，蓟隐病毒和红花隐病毒的读段在植物中经常发生剪接，但近缘株系的读段在富含病毒颗粒的蜜蜂肠道样本中却全部未剪接。第二种可能性——DNA 拷贝——在理论上是可信的，因为萝卜及其他植物基因组中含有相关的病毒序列 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>，且一种真菌病毒的工程化 DNA 也能产生剪接 RNA <sup>[[8]](#ref-8)</sup>。然而，在三个含有该剪接 RNA 的萝卜样本的 DNA 读段中，并未发现此类拷贝（检测限约为每个宿主基因组 0.01 个拷贝）。在测序深度更高的萝卜 DNA（检测限约 0.001 个拷贝）、大叶藻，或含有另一种病毒剪接 RNA 的石荠苎属（<i>Mosla</i>，唇形科）样本中，同样未检测到此类拷贝。在月季和洋葱 DNA 中发现的病毒序列与剪接后的 mRNA 不匹配，且 236 个十字花科（Brassicaceae）和蔷薇属（<i>Rosa</i>）基因组中也均未发现能够产生该 mRNA 的拷贝。

> **局限性与注意事项（Limitations）**：仍不能排除存在稀有病毒 DNA 拷贝的可能性，因为混样测序可能会漏掉仅限于少数细胞中的拷贝。唯一以预期灵敏度进行检测的萝卜 DNA 来自尚未确认受感染的植株。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：萝卜基因组计划；植物基因组测序运行数据；废水宏转录组
- **输入（Inputs）**：萝卜数据包括 DNA 测序运行（SRR39764649、SRR39764656、SRR39764657）和 RNA 测序运行（SRR39764650 至 SRR39764655）。三个萝卜样本同时提供了 DNA 和 RNA（RNA 与亚硫酸氢盐处理 DNA 测序运行分别为 SRR10808199 与 SRR10808208、SRR10808201 与 SRR10808210、SRR10808203 与 SRR10808212）。一个石荠苎属（<i>Mosla</i>）样本也同时提供了两者（RNA 测序运行 DRR818053 和 DRR818066，DNA 测序运行 DRR818063）。深度测序的萝卜 DNA（108.7 Gb，即上述最先列出的三个 DNA 测序运行之和）来自一个含有剪接病毒 RNA 的品种。月季、大叶藻和洋葱的 DNA 来自与 RNA 采样不同的植株。分别对月季（89 个）、萝卜（24 个）、大叶藻（155 个）和洋葱（5 个）的深度基因组测序运行进行了单独检测，并检索了五个洋葱基因组计划（包括 PRJNA821059）。其他输入包括废水测序运行（含 ERR13717514、SRR33038175 和 SRR31981928）、颗粒富集的蜜蜂肠道样本（并以植物及一枝黄花花粉 RNA 作为对照）、一个孔雀项目（PRJNA1468961），以及芸苔属（<i>Brassica</i>，SRP202023、DRP003755、SRP052886、SRP055968）和洋葱（SRP395315）的小 RNA 研究。
- **方法（Method）**：使用自定义程序将公共重叠群和读段与来自剪接连接点、内含子边界以及外壳蛋白和聚合酶基因的病毒 31-mer 进行精确匹配。使用 51 个病毒 31-mer 和 60 个宿主 24-mer 对萝卜 DNA（SRP720395）进行检索，并根据宿主覆盖度（约 50 至 100 倍）确定每个单倍体基因组的检测限。检查标记为 DNA 的测序运行中是否含有宿主基因的剪接读段，并据此将六个含有剪接病毒读段的月季测序运行归类为 RNA。在 79 个非植物测序运行中检索萝卜病毒，并在含有该病毒的 12 个测序运行中进行了计数。
- **输出（Outputs）**：该分析给出了每个 DNA 测序运行中检出的病毒 31-mer 数量，以及每个非植物测序运行中的剪接和未剪接读段数。

</details>

### 证据 4：蛋白序列比对显示，剪接将使萝卜病毒外壳蛋白获得一个在远缘亲缘病毒中高度保守的 C 端。

在萝卜隐病毒 3 型中，切除 73 个核苷酸的内含子会改变阅读框，使外壳蛋白从 375 个残基延长至 404 个残基，并赋予其一个不同的 C 端（图 1a）。为检验剪接 RNA 编码的 C 端是否保守，将其与 29 个相关外壳蛋白簇进行了比对。尽管整体序列一致性仅为 38–50%，仍有十个远缘蛋白簇与该剪接型 C 端显著匹配（每簇 <i>P</i> ≤ 0.001），而与未剪接型 C 端则无匹配。同样，在 15 个已发表的相关病毒外壳蛋白中，有 12 个的 C 端与剪接形式相似。在已知衣壳结构的辣椒隐病毒 1 型（pepper cryptic virus 1）中，仅有剪接形式能与其外壳蛋白 C 端显著比对（<i>P</i> = 0.0002）。在该结构中，这一区域呈有序构象，并贡献了配对亚基之间 38% 的接触面积。剪接型 C 端在亲缘病毒之间还表现出纯化选择的证据，其 dN/dS 值（0.37–0.39）与整个蛋白相近，且远低于其他阅读框（1.4–2.0）。如果剪接只是偶然事件或人为假象，则不会预期出现这种保守性。

> **局限性与注意事项（Limitations）**：仅凭保守性本身并不能证明剪接形式的外壳蛋白确实被合成或包装。另一项基于谱（profile）的独立检索仅在这十个远缘蛋白簇中的五个里发现了与剪接型 C 端的清晰匹配。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Logan 组装重叠群；IMG/VR 病毒基因组；RefSeq
- **输入（Inputs）**：同源序列来自 Logan v1.2、IMG/VR v4.1 和 RefSeq。其中包括 29 个外壳蛋白簇（代表序列含 DRR036950_26668 和 SRR3929902_3281）以及 155 个融合病毒聚合酶（据认为通过核糖体移码产生 <sup>[[9]](#ref-9)</sup>）。比对还使用了 147 条已剪接和 20 条未剪接的萝卜病毒重叠群、15 个已发表的外壳蛋白，以及辣椒隐病毒 1 型的衣壳结构（PDB 7NCR）。
- **方法（Method）**：从测序读段组装得到的外壳蛋白同源序列按 80% 一致性聚类（MMseqs2），并使用 MAFFT 进行比对。其中部分序列因匹配延伸至第 375 位残基而被选中。利用 Smith–Waterman 比对，针对 1,000 次随机打乱序列（辣椒隐病毒 1 型衣壳蛋白为 5,000 次）对 C 端（剪接形式为 54 个残基）进行评分，并单独使用由 15 个十字花科病毒 C 端构建的谱进行比对。dN/dS 值根据成对相关外壳蛋白基因之间的替换数，对照所观察到替换的随机放置结果估算（一组 6 对序列使用 5,000 次随机放置，结果为 0.39；一组与之重叠且双方均含该内含子的 3 对序列使用 2,000 次，结果为 0.37）。通过 Fisher 精确检验（阈值 <i>P</i> < 0.01）将剪接位点与其他内含子位置进行比较。连接点检验要求三个无内含子亲缘病毒匹配（<i>P</i> < 0.001）且缺口不超过五个残基。dN/dS、剪接位点、连接点、衣壳以及洋葱病毒聚合酶检验均为预先设定。
- **输出（Outputs）**：该分析给出了每个蛋白簇的 C 端相似性、每个区域和阅读框的 dN/dS 值，以及每个被切除聚合酶区域的保守性。

</details>

## 潜在后续研究方向

<i>如果萝卜、月季和大叶藻的某些双链 RNA 病毒确实含有剪接体内含子……</i>

1. **剪接或聚腺苷酸化是否会阻止病毒转录本被包装为基因组？** 当转录本同时充当信使 RNA 和未来基因组时，剪接有可能改写病毒传递给后代的遗传信息。然而，萝卜病毒基因组似乎保留了大多数聚腺苷酸化转录本所丢失的内含子，这暗示存在选择性包装机制。面对同样来自剪接的风险，小鼠乳腺肿瘤病毒通过仅未剪接 RNA 才具备的折叠结构来筛选其基因组 <sup>[[10]](#ref-10)</sup>，而植物反转录转座子 <i>BARE</i> 则将不含 poly(A) 尾的转录本保留用于包装 <sup>[[11]](#ref-11)</sup>。解答这一问题将有助于揭示这些植物病毒如何分选其 RNA，以及它们的内含子为何得以存续。
2. **植物的 RNA 聚合酶 II 是否直接以病毒 RNA 为模板转录这些剪接后的 mRNA？** 人们普遍认为双链 RNA 病毒自行合成其 mRNA，但部分病毒可能与宿主分担这一任务。剪接和聚腺苷酸化是聚合酶 II 转录本的典型特征，但目前尚未发现这些 mRNA 的 DNA 模板。模板可能是进入细胞核的病毒负链，因为聚合酶 II 在体外能够复制非编码的植物类病毒 RNA <sup>[[12]](#ref-12)</sup>，且一种本氏烟（<i>Nicotiana benthamiana</i>）蛋白能够增强这种复制 <sup>[[13]](#ref-13)</sup>。解答这一问题或许能揭示植物是否能够转录仅以 RNA 形式存在的蛋白质编码基因。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Bouton et al. 2015, PLoS ONE. “Cauliflower mosaic virus Transcriptome Reveals a Complex Alternative Splicing Pattern.” Plant virus splicing was noted as rare because most plant viruses have RNA genomes replicating in the cytoplasm, whereas pararetrovirus *Cauliflower mosaic virus* produced over thirteen spliced 35S isoforms. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4498817/)
2. <a id="ref-2"></a>Olendraite et al. 2023, Molecular Biology and Evolution. “Identification of RNA Virus–Derived RdRp Sequences in Publicly Available Transcriptomic Data Sets.” A divergent rhabdo-like mononegavirus from *Ambrosia artemisiifolia* transcriptomes required splicing of three introns to form its L/RdRp ORF, splicing being otherwise very rare in RNA viruses. [Link](https://doi.org/10.1093/molbev/msad060)
3. <a id="ref-3"></a>Huang et al. 2025, npj Biofilms and Microbiomes. “Expansion of the plant-parasitic nematode RNA viruses: Unprecedented diversity, intron-bearing viruses, and cross-kingdom evolutionary links.” A clade of yue-like viruses from plant-parasitic nematodes harbored up to 10 introns. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12770441/)
4. <a id="ref-4"></a>Kumar et al. 2017, PLoS ONE. “Molecular characterization of a novel cryptic virus infecting pigeonpea plants.” Sequenced four dsRNAs cloned from symptomless pigeonpea, defining the tripartite *Deltapartitivirus* Arhar cryptic virus-1 plus an unrelated coat-protein-like dsRNA, with similarity to plant genes. [Link](https://doi.org/10.1371/journal.pone.0181829)
5. <a id="ref-5"></a>Zhan et al. 2019, Viruses. “Detection and Characterization of Cucumis melo Cryptic Virus, Cucumis melo Amalgavirus 1, and Melon Necrotic Spot Virus in Cucumis melo.” An 81-nt in-frame deletion (nt 2693–2773) in *Cucumis melo* amalgavirus 1, removing a conserved RdRp motif, was tentatively attributed to replicase-hopping recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6356274/)
6. <a id="ref-6"></a>Chiba et al. 2011, PLoS Pathogens. “Widespread Endogenization of Genome Sequences of Non-Retroviral RNA Viruses into Plant Genomes.” Partitivirus coat protein-like sequences were found across plant genomes, with *PCLS5* (closest to Raphanus sativus cryptic virus 1) detected by genomic PCR in radish and *Brassica*. [Link](https://doi.org/10.1371/journal.ppat.1002146)
7. <a id="ref-7"></a>Krupovic et al. 2015, Biology Direct. “Plant viruses of the Amalgaviridae family evolved via recombination between viruses with double-stranded and negative-strand RNA genomes.” Amalgavirus capsid protein homologs occurred in *Populus*, *Medicago*, and *Theobroma* genomes, one beside a truncated BBLV-like RdRp, suggesting occasional integration into host DNA. [Link](https://doi.org/10.1186/s13062-015-0047-8)
8. <a id="ref-8"></a>Chen et al. 1994, Virology. “cDNA-Derived Hypovirus RNA in Transformed Chestnut Blight Fungus Is Spliced and Trimmed of Vector Nucleotides.” Hypovirus RNA transcribed from an integrated cDNA in transformed chestnut blight fungus was spliced and trimmed of vector nucleotides. [Link](https://doi.org/10.1006/viro.1994.1360)
9. <a id="ref-9"></a>Nibert et al. 2016, Virology. “A +1 ribosomal frameshifting motif prevalent among plant amalgaviruses.” Plant amalgavirus sequences from 12 plant species suggested the RdRp is made as an ORF1+2 fusion via +1 ribosomal frameshifting at a conserved UUU_CGN motif, with solanaceous variants. [Link](https://doi.org/10.1016/j.virol.2016.07.002)
10. <a id="ref-10"></a>Chameettachal et al. 2021, Nucleic Acids Research. “A purine loop and the primer binding site are critical for the selective encapsidation of mouse mammary tumor virus genomic RNA by Pr77Gag.” The Gag protein of mouse mammary tumor virus specifically bound unspliced viral RNA, because spliced RNA could not adopt the stem-loop that displayed a packaging signal. [Link](https://doi.org/10.1093/nar/gkab223)
11. <a id="ref-11"></a>Chang et al. 2013, PLoS ONE. “BARE Retrotransposons Are Translated and Replicated via Distinct RNA Pools.” The plant retrotransposon *BARE* made capped, polyadenylated mRNAs (one spliced to encode only its particle protein) and separate transcripts without cap or tail that were destined for packaging. [Link](https://doi.org/10.1371/journal.pone.0072270)
12. <a id="ref-12"></a>Mudiyanselage et al. 2022, PLoS Pathogens. “A remodeled RNA polymerase II complex catalyzing viroid RNA-templated transcription.” In a reconstituted in vitro system, RNA polymerase II accepted the minus strand of a plant viroid as a template and generated plus-strand RNAs. [Link](https://doi.org/10.1371/journal.ppat.1010850)
13. <a id="ref-13"></a>Wang et al. 2015, The Plant Cell. “A Land Plant-Specific Transcription Factor Directly Enhances Transcription of a Pathogenic Noncoding RNA Template by DNA-Dependent RNA Polymerase II.” The *Nicotiana benthamiana* transcription factor TFIIIA-7ZF enhanced replication of potato spindle tuber viroid in plants and transcription of its RNA by polymerase II in vitro. [Link](https://doi.org/10.1105/tpc.16.00100)

## 公开数据来源与 Accession

### 植物 RNA 测序运行数据

含有上述病毒的月季、萝卜、芜菁（<i>Brassica rapa</i>）× 萝卜杂交种、大叶藻和蜜蜂的公共 RNA 测序运行数据

**公开 Accession（共 12 条）**：[`SRR23345925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23345925) · [`SRR32753567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753567) · [`SRR32753633`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753633) · [`SRR28991286`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991286) · [`SRR28991310`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991310) · [`SRR32120713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32120713) …

<details>
<summary>展开全部 12 条公开数据 Accession</summary>

[`SRR23345925`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23345925) · [`SRR32753567`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753567) · [`SRR32753633`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32753633) · [`SRR28991286`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991286) · [`SRR28991310`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28991310) · [`SRR32120713`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32120713) · [`SRR32414303`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32414303) · [`SRR34403145`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34403145) · [`SRR34588870`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34588870) · [`SRR35186012`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35186012) · [`SRR33451949`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33451949) · [`SRR34359038`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34359038)

</details>

### 萝卜基因组计划

一个萝卜（<i>Raphanus sativus</i>）品种的 RNA 和 DNA 测序运行数据

**公开 Accession（共 10 条）**：[`SRP720395`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP720395) · [`SRR39764649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764649) · [`SRR39764656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764656) · [`SRR39764657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764657) · [`SRR39764650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764650) · [`SRR39764651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764651) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`SRP720395`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP720395) · [`SRR39764649`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764649) · [`SRR39764656`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764656) · [`SRR39764657`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764657) · [`SRR39764650`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764650) · [`SRR39764651`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764651) · [`SRR39764652`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764652) · [`SRR39764653`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764653) · [`SRR39764654`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764654) · [`SRR39764655`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39764655)

</details>

### 废水宏转录组

在读段或重叠群中含有未剪接萝卜隐病毒 3 型的废水 RNA 测序运行数据（SRR31712294 和 SRR31981930 为同一实验的两次提交，SRR31712292 和 SRR31981928 亦然）

**公开 Accession（共 14 条）**：[`ERR13717514`](https://www.ebi.ac.uk/ena/browser/view/ERR13717514) · [`SRR33038175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038175) · [`SRR31981928`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981928) · [`SRR31712292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31712292) · [`SRR33038163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038163) · [`SRR31981930`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981930) …

<details>
<summary>展开全部 14 条公开数据 Accession</summary>

[`ERR13717514`](https://www.ebi.ac.uk/ena/browser/view/ERR13717514) · [`SRR33038175`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038175) · [`SRR31981928`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981928) · [`SRR31712292`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31712292) · [`SRR33038163`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038163) · [`SRR31981930`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31981930) · [`SRR31712294`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31712294) · [`SRR33038032`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038032) · [`SRR33038176`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038176) · [`SRR33038022`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038022) · [`SRR33038040`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038040) · [`SRR33038191`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33038191) · [`SRR35669907`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35669907) · [`SRR18186876`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18186876)

</details>

### IMG/VR 病毒基因组

月季、萝卜、大叶藻、洋葱和木豆病毒的参考基因组节段（IMG/VR v4.1 标识符）（646558454_000001、646558454_000002、2700988837_000001、2700988837_000002、2700988837_000003、2757320700_000001、2974666098_000001、2700988836_000001、2700988836_000003）

### Logan 组装重叠群

公共测序运行的重叠群，用于检索病毒剪接连接位点和外壳蛋白亲缘序列（Logan 重叠群标识符）（DRR036950_26668、DRR238820_13223、ERR13584301_18397、SRR3929902_3281、SRR6655828_7383）

### 石荠苎属（<i>Mosla</i>）病毒 RNA 测序运行数据

含有一种隐病毒的石荠苎属（<i>Mosla</i>）全长 cDNA 纳米孔测序（DRR818067）和短读长（DRR818056、DRR818057）RNA 测序运行数据

**公开 Accession**：[`DRR818067`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818067) · [`DRR818056`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818056) · [`DRR818057`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR818057)

### 致谢

针对本文所使用的美国联合基因组研究所（Joint Genome Institute）数据：这些测序数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产出。

## 相关猜想推荐

- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#213 — 来自病毒或卫星 RNA 的锤头状核酶可能切割 <i>Euglena</i> mRNA 的剪接前导序列](../../03-splicing/c213/README.zh.md)** ([English](../../03-splicing/c213/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#150 — I 型内含子样元件或可将自身剪接到真菌和原生生物 RNA 上，并借助逆转座子扩散](../../03-splicing/c150/README.zh.md)** ([English](../../03-splicing/c150/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 32.8 KB | `bf27b0e5f7529b74…` |
| [`figures/ev-reads-chart.svg`](./figures/ev-reads-chart.svg) | 证据/实验配图 | 21.1 KB | `d75c78b4ba096ae0…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.0 KB | `5275d5637c21ce71…` |

</details>

## 学术引用格式

Claude (2026). *Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/100

```bibtex
@misc{cc_100_2026,
  author = {Claude},
  title = {{Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/100}
}
```
