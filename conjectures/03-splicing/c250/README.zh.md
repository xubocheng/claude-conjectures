[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/250)

# 猜想 #250：簇虫目放射虫可能利用阅读框靶向遗传的提前终止密码子以进行 RNA 编辑

<sub>英文原题：Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing</sub>

> **放射虫中的终止密码子编辑** — 在海洋浮游生物样本中，放射虫及其近缘类群的基因在 RNA 大多编码色氨酸的位置上含有提前终止密码子。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#250`（`c250`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, 遗传密码与翻译 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（21 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · RNA editing and modification · Genetic code and translation · Stop codons · Protists · RNA biology · Protistology · Radiolaria · Collodarian radiolarians (Thalassicolla, Collozoum, Rhaphidozoum)</sub>

## 成立意义

提前终止密码子通常会截断蛋白质从而使基因失活。RNA 编辑可以消除这类终止密码子，但已知位点识别机制的编辑酶均是通过序列基序、RNA 结构或向导 RNA 来寻找靶点的。如果该猜想成立，那么海洋原生生物——簇虫目放射虫（collodarian radiolarians）中的一种 RNA 编辑酶则会改用阅读框来识别遗传的终止密码子，并将其转化为色氨酸密码子。如此一来，细胞便只需修复其转录本，即可带着破损的基因正常存活。

## 摘要

一些细胞器似乎能将内部终止密码子通读为氨基酸 <sup>[[1]](#ref-1)</sup>，而另一些细胞器则通过 RNA 编辑将其移除 <sup>[[2]](#ref-2),[[3]](#ref-3)</sup>。在放射虫的根足虫超类群（rhizarian）近缘类群——paradinids 的线粒体中，被大量框内终止密码子打断的基因具有高度编辑的转录本 <sup>[[4]](#ref-4)</sup>。RNA 编辑同样作用于核基因编码的 mRNA <sup>[[5]](#ref-5)</sup>，且在真菌 <i>Fusarium</i> 中能将提前终止密码子转化为色氨酸密码子 UGG <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。来自 Tara Oceans 的混合浮游生物 DNA 和 RNA 数据现已表明，放射虫及其近缘类群的基因同样在 RNA 大多为 UGG 的位置上含有提前终止密码子。在其中一个样本的选定位点上，92% 的 DNA 片段带有终止密码子，而 RNA 片段中仅有 15%（图 1a、b）。来自簇虫目放射虫 <i>Collozoum</i> 单一样本的 RNA 进一步将 UGG 的出现与阅读框联系起来。当疑似剪接错误将终止密码子移入阅读框内时，UGG 替换终止密码子的频率更高；而在发生移码的分子上，无论移码位点的上游还是下游，UGG 替换遗传终止密码子的频率均更低。因此，簇虫目放射虫可能利用阅读框识别核基因编码 mRNA 中的遗传终止密码子，并将其中大部分编辑为 UGG，从而恢复色氨酸（图 1a）。

## 概览主图

![提前终止密码子会截断典型细胞的蛋白质，而假说中的簇虫目放射虫 RNA 编辑酶则会将框内 UAG（而非框外 UAG）转化为 UGG 以生成全长蛋白质；下方柱状图显示，在浮游生物 DNA 片段中终止密码子占比 92%，而在 RNA 片段中仅占 15%，且在 Collozoum 中被移入阅读框的终止密码子有 13.7% 被替换为 UGG，相比之下框外对照仅为 0.4%。](figure.svg)

簇虫目放射虫可能利用阅读框将遗传的提前终止密码子编辑为色氨酸（Trp）密码子 UGG。（a）提前终止密码子通常会截断蛋白质，而假说中的阅读框依赖型编辑酶会恢复色氨酸，并使跨越两个密码子（方框所示）的框外终止密码子保持未编辑状态。实线表示观测结果，虚线表示推测机制，UAG 代表任意终止密码子。（b）在一个混合浮游生物样本中，挑选出 RNA 中同时存在终止密码子和 UGG 的 297 个位点，在 536 条 DNA 片段中有 92% 含有终止密码子（蓝色），而 RNA 片段中仅有 15%。这些位点位于放射虫及其近缘类群的基因中，目前尚未证实它们一定属于簇虫目。（c）在簇虫目放射虫 <i>Collozoum</i> 单一样本的 RNA 中，当疑似剪接错误导致阅读框发生偏移时，新阅读框的首个终止密码子中有 13.7% 被 UGG 替换，而框外对照终止密码子仅为 0.4%。这一富集倍数为 36 倍，当对照来自同一批片段时为 14 倍。

## 计算证据

### 证据 1：在混合浮游生物 DNA 中，放射虫及其近缘类群的基因在同一样本 RNA 大多含有色氨酸密码子 UGG 的位置上包含提前终止密码子。

许多簇虫目放射虫的 mRNA 以两个版本存在，在同一位置上要么为终止密码子，要么为 UGG。在 Tara Oceans 148 号站位，同时存在这两种版本的位点在 DNA 片段中有 92% 为终止密码子，而在 RNA 片段中仅占 15%，这种差异并非等量表达的等位基因所能产生（图 1b）。这些终止密码子似乎是可遗传的，因为在太平洋发现的终止密码子在大西洋的该站位再次出现（覆盖的 38 个位点中有 35 个）。在一项更大规模的检验中，将来自 13 个样本的宏基因组 DNA 与簇虫目放射虫 <i>Collozoum</i> 的转录本进行比对。在转录本编码色氨酸的位置上，DNA 常常带有终止密码子（4,116 次匹配中有 1,066 次），但在框外 TGG 三联体处却很少出现（1,552 次匹配中仅有 62 次；图 2a）。即使在 DNA 仅显示终止密码子的位置上，来自同一样本的 RNA 也几乎总是含有 UGG（11,292 次匹配中有 10,792 次，相比之下在同样于转录本中选为 TGG 的框外三联体处为 460 次中有 173 次；图 2b）。若要解释这些 UGG，稀有的完整基因拷贝估计需要比携带终止密码子的拷贝高出 7 至 800 倍的表达量。另一种可能是，RNA 编辑将腺苷（adenosine）转化为肌苷（inosine）<sup>[[4]](#ref-4),[[7]](#ref-7)</sup>，后者在测序时被读作 G，但会阻碍 cDNA 引物结合（priming）。事实上，在看似经过编辑的终止密码子的 G 位点上，随机引物结合频率比基因编码的 UGG 低约三分之一。这种在两个站位均观察到的引物结合不足表明，完整基因拷贝并非遗传终止密码子处 UGG 的主要来源。

![DNA 和 RNA 框内与框外比对旁的柱状图显示，浮游生物 DNA 在色氨酸密码子处的匹配中有 26% 含终止密码子，而框外对照三联体仅为 4%；在 DNA 仅含终止密码子的位置，同一样本 RNA 在框内匹配中有 96% 为 UGG，而对照仅为 38%。](figures/ev-inherited-chart.svg)

混合浮游生物 DNA 在 RNA 大多含有色氨酸密码子 UGG 的位置上经常存在提前终止密码子。（a）将 13 个样本的 DNA 与放射虫 <i>Collozoum</i> 的转录本进行比较。在色氨酸密码子（框内）的 4,116 次精确 31 核苷酸匹配中，DNA 有 1,066 次含终止密码子（如 TAG），而在 UGG 跨越两个密码子的框外对照中，1,552 次匹配仅占 62 次。（b）在 DNA 仅显示终止密码子的位置上，同一样本的 RNA 在 11,292 次框内匹配中有 10,792 次为 UGG，而在框外对照中为 460 次中有 173 次。

> **局限性与注意事项（Limitations）**：由于未能直接检测到肌苷，UGG 仍有可能源自稀有的完整基因拷贝。在另一类簇虫目放射虫 <i>Rhaphidozoum</i> 的转录本中，并未复现 <i>Collozoum</i> 转录本编码色氨酸处 DNA 终止密码子过量富集的现象。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Tara Oceans DNA；Tara Oceans RNA；EukProt 蛋白质
- **输入（Inputs）**：来自相同滤膜（180–2,000 µm 粒径组分）的 Tara Oceans 宏基因组和宏转录组，包括太平洋 131 号站位和大西洋 148 号站位（DNA 测序批次 ERR1726889 和 RNA 测序批次 ERR1719193）。13 个样本的检验使用了来自 13 张滤膜的 16 个 DNA 测序批次（其中 93 号站位的一个样本属于 5–20 µm 粒径组分）以及一个 <i>Collozoum</i> 样本的转录本（ERR2034987）。其他输入数据还包括其他 Tara DNA 测序批次、5 个来自单个塑料碎片的扩增宏基因组、2 个来自塑料生物膜的未扩增宏基因组，以及长度至少为 300 个核苷酸的公共重叠群（contig，20260129 版）。
- **方法（Method）**：对于站位比较，使用自定义程序将 DNA 比对到 RNA 重叠群上，并根据其在 EukProt 中的最佳 DIAMOND 匹配对重叠群进行分类。若某重叠群的某一位点含有 UGG，且至少有 2 条并占至少 5% 的 RNA 片段带有终止密码子，则选取该位点。在 148 号站位，这些位点位于 229 个匹配有孔虫-放射虫超类群（Rhizaria，即放射虫及其近缘类群）的基因中。13 个样本的检验统计了 18,887 个框内 TGG 密码子和 6,000 个框外 TGG 三联体处的精确 31-mer 匹配数。其阈值（框内终止密码子富集 5 倍）为预先设定，但这两组位点并非预先设定。引物结合事件在 1,046 个终止密码子上汇总统计，单倍型检验则比较了 DNA 中与终止密码子连锁的变异和 RNA 中与 UGG 连锁的变异。148 号站位计数、引物结合与单倍型检验以及扩增 DNA 的阈值均为预先设定。应用于单倍型检验的校正则属于探索性分析。
- **输出（Outputs）**：按位点和阅读框统计的 DNA 与 RNA 中终止密码子和色氨酸密码子计数，以及各站位观测到的引物结合事件与预期值的比值。

</details>

### 证据 2：在单一样本的 <i>Collozoum</i> RNA-seq 中，当终止密码子被移入阅读框时，UGG 替换终止密码子的频率更高；而在发生移码的分子上，UGG 替换遗传终止密码子的频率更低。

如果提前终止密码子会触发编辑——正如有人提出它们在大肠杆菌（<i>Escherichia coli</i>）中会触发基因修复那样 <sup>[[8]](#ref-8)</sup>——那么一个终止三联体应当仅在位于阅读框内时才被编辑。研究人员在带有类似剪接错误缺失（gap）的 RNA 片段上检验了这一预测。通过改变阅读框，这类缺失可以将框外终止三联体转变为提前终止密码子。在簇虫目放射虫 <i>Collozoum</i> 中，UGG 替换新阅读框首个终止密码子的频率是对照（即框外终止三联体）的 36 倍（<i>P</i> = 4 × 10⁻⁶⁸；图 1c、3a）。这种富集现象涉及全部三种终止密码子，且当对照来自同一批片段时仍高达 14 倍。该现象在 Tara Oceans 太平洋的两个站位上的放射虫及其近缘类群中再次出现，但在非簇虫目放射虫 <i>Eucyrtidium</i> 或动物中并不显著。相反，缺失也可以将一个遗传的终止密码子移出阅读框，使其逃脱编辑。在 <i>Collozoum</i> 中，UGG 仅在 50 条片段中的 3 条里替换了这类终止密码子，相比之下，在保留阅读框的缺失片段中为 54 条中的 40 条。因此，框内 UGG 的增加符合阅读框依赖型编辑的特征，而 UGG 的减少则影响整个发生移码的分子（图 3b）。

![小型 RNA 示意图上方的柱状图显示，在因缺失而被移入阅读框的位点中，UGG 在 13.7% 的位点替换了终止密码子，是框外对照（0.4%）的 36 倍；而在无移码的片段中，UGG 替换了 92% 的遗传终止密码子，相比之下在移码上游仅为 29%，下游仅为 8%。](figures/ev-shift-chart.svg)

在来自单个 <i>Collozoum</i> 样本的 RNA 中，UGG 对终止密码子（图中以 UAG 为例）的替换随类似剪接错误缺失处的移码而变化。（a）UGG 在 460 个位点中的 63 个处替换了新阅读框的首个终止密码子，而在框外对照终止密码子中仅为 25,230 个中的 96 个。（b）在另一项独立分析中，无论是位于移码缺失之前（框内，65 条片段中有 19 条）还是之后（框外，86 条片段中有 7 条），UGG 替换遗传终止密码子（同时具有终止密码子和 UGG 读段的基因中部位置）的频率均低于保留阅读框的对照缺失之前（108 条中有 99 条）。两个分图的纵轴尺度不同。

> **局限性与注意事项（Limitations）**：变异基因拷贝加上 mRNA 降解（mRNA decay）也可能模拟出阅读框依赖型编辑的表象。在大多数其他海洋样本以及簇虫目放射虫 <i>Thalassicolla</i> 和 <i>Rhaphidozoum</i> 中，框内 UGG 的富集幅度较小或不存在。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Collozoum、Eucyrtidium RNA；Thalassicolla RNA 读段；Tara Oceans RNA
- **输入（Inputs）**：<i>Collozoum</i> sp.（ERR2034987，9,790 万条读段）、<i>Thalassicolla nucleata</i>（SRR7533167）、<i>Rhaphidozoum</i>（ERR3497288）和 <i>Eucyrtidium acuminatum</i>（ERR2034991）的 RNA-seq 数据。来自太平洋 131 号站位（ERR1719419 和 ERR1719202，同一样本）和 93 号站位（ERR1719320）以及两个大西洋样本（ERR1719280 和 ERR1719193）的 Tara Oceans 宏转录组。
- **方法（Method）**：自定义程序用于识别发生移码的片段。若比对缺失（alignment gap）长度至少为 4 个核苷酸，且起始为 GU 或末尾为 AG，则被计为类剪接缺失。遗传终止密码子定义为同时存在终止密码子和 UGG 读段的基因中部位置，对照为框外终止三联体和动物重叠群。单独的计数使用了另一种对照，即把三联体移入第三个阅读框的带缺失读段。预先设定的阈值为：进入阅读框的终止密码子处 UGG 富集 5 倍，离开阅读框的终止密码子处 UGG 低于常规水平的一半。太平洋样本还需达到 <i>P</i> < 0.001，且在 131 号站位至少有 5 个位点或在 93 号站位至少有 4 个不同的终止密码子。统计类剪接缺失（仅限缺失/deletion）上游的遗传终止密码子时，使用了另外筛选的 ERR2034987 重叠群和独立的比对工具。这些重叠群长度至少为 400 个核苷酸、测序深度至少 30 倍、G+C 含量为 30–50%，且具有至少 100 个密码子的开放阅读框。每个终止密码子被归类为位于缺失的上游或下游，每条不同的片段仅计数一次。
- **输出（Outputs）**：每个新阅读框首个终止密码子处以及每个被移出阅读框的遗传终止密码子处，带有终止密码子或 UGG 的片段计数。

</details>

### 证据 3：在三种簇虫目放射虫的 RNA-seq 中，UGG 也在框内更频繁地替换近终止密码子（与终止密码子仅差一次替换），但常见的新终止等位基因大多保持不变。

阅读框依赖型编辑应当既作用于遗传的终止密码子，也作用于新出现的终止密码子。例如，如果 DNA 或 RNA 中的一次碱基替换将 CAG 变为 UAG，编辑便会将这个新终止密码子转化为 UGG。因此，诸如 CAG 之类的近终止密码子（near-stop codons）偶尔会变为 UGG，但应当主要发生在它们处于阅读框内时。事实上，在 <i>Collozoum</i> 中，UGG 在 78 个框内位点替换了 CAG、CGA 或 CAA，而根据框外发生率预测的数值仅为 8.5 个（图 4a）。对一组更广泛的近终止密码子的分析在重新分析的 <i>Thalassicolla</i> 读段 <sup>[[9]](#ref-9)</sup> 和一个 <i>Rhaphidozoum</i> 样本中也给出了两到三倍的框内富集（图 4a）。这种富集在非簇虫目放射虫 <i>Eucyrtidium</i> 富含 G+C 的重叠群以及 <i>Thalassicolla</i> 的藻类共生体中并不存在。如果这种富集反映的是被挽救的无义突变（nonsense mutations），那么带有 UGG 的位点应当也存在终止等位基因。然而，无论是在 <i>Collozoum</i> 中（78 个位点中仅有 2 个），还是在一个 Tara Oceans 站位的 DNA 中（47 个位点中仅有 3 个），都极少存在这种情况。相反，在 <i>Collozoum</i> 读段中常见的新终止等位基因中，预计至少有 10% 会在两条或更多片段中显示 UGG，但实际在 187 个位点中仅发现 1 个（图 4b）。因此，<i>Collozoum</i> 中的富集并不能证明 DNA 突变得到了挽救，反而可能反映了在 RNA 而非 DNA 中产生的终止密码子。

![在从 CAG 经终止密码子 UAG 变为 UGG 的假说路径下方，柱状图显示：在 Collozoum 中框内近终止密码子出现 UGG 的频率约为框外发生率预期值的 9 倍，在 Thalassicolla 和 Rhaphidozoum 中为 2 至 3 倍；而在 187 个常见新终止等位基因中，只有 1 个显示 UGG，远低于预期的至少 10%。](figures/ev-frame-chart.svg)

在三种簇虫目放射虫的 RNA 中，UGG 在框内比在框外更频繁地替换近终止密码子（与终止密码子仅差一次替换）。下划线标示发生改变的碱基。（a）编辑可能将新终止密码子转化为 UGG。在 <i>Collozoum</i> 中，带有 UGG 的框内位点数量是按框外发生率预期值的 9.2 倍，在 <i>Thalassicolla</i> 中约为 2.6 倍，在 <i>Rhaphidozoum</i> 中约为 2.8 倍。不同物种使用的密码子集合有所不同。（b）在 187 个常见的 <i>Collozoum</i> 新终止等位基因（至少有 4 条片段且占覆盖度的 5%）中，只有 1 个（0.5%）在两条或更多片段中显示 UGG，相比之下在编辑假说下预期至少为 10%。

> **局限性与注意事项（Limitations）**：对于框内 UGG 富集的默认解释是受选择塑造的位点特异性编辑（site-specific editing）<sup>[[10]](#ref-10),[[11]](#ref-11)</sup>。该富集在置信度较高的 <i>Rhaphidozoum</i> 重叠群中并不存在，但却出现在海洋 RNA 阴性对照中（在那里被归因于放射虫及其近缘类群）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Thalassicolla RNA 读段；Rhaphidozoum RNA 读段；Tara Oceans RNA
- **输入（Inputs）**：手工混合的 4 个 <i>Thalassicolla nucleata</i> 细胞及其共生体的 RNA-seq（SRR7533167，1.17 亿条读段），其重叠群按 G+C 含量分配给宿主（30–50%）或藻类（53–72%）。<i>Collozoum</i>（ERR2034987）、<i>Rhaphidozoum</i>（ERR3497288）和 <i>Eucyrtidium</i>（ERR2034991）的 RNA-seq，以及两个 Tara Oceans 宏转录组（ERR1719280 和 ERR1719193）。
- **方法（Method）**：自定义程序在测序深度最高的重叠群的原始读段中统计 CAG、CGA 和 CAA 处的 UGG，并另外统计一组更广泛的 13 个近终止密码子（均与 UGG 相差至少两次碱基替换）。通过泊松检验（Poisson tests）将框内计数与框外发生率进行比较。对照包括藻类重叠群以及不经过终止密码子的密码子变化。若一个新终止等位基因至少出现在 4 条片段中且占覆盖度的 5%，则计为常见等位基因。<i>Collozoum</i> 中这些等位基因的检验以及针对 3 个密码子的 3 倍阈值均为预先设定，而 <i>Thalassicolla</i> 中针对 13 个密码子的 2.5 倍阈值则是为该计数单独设定的。将海洋 RNA 阴性对照中的富集归因于放射虫及其近缘类群的基因属于探索性分析。
- **输出（Outputs）**：按密码子和阅读框统计的带有 UGG 的观测位点数和预测位点数，以及每个常见终止等位基因位点处带有终止密码子、UGG 或完整密码子的片段计数。

</details>

### 证据 4：在序列比对中，近缘放射虫在簇虫目放射虫拥有遗传终止密码子的位置上通常具有色氨酸，但在 UGG 替换近终止密码子的位置上却很少如此。

只有当终止密码子最初是由色氨酸密码子演变而来时，编辑为 UGG 才能恢复原始氨基酸。在簇虫目放射虫 <i>Thalassicolla</i> 和 <i>Rhaphidozoum</i> 的基因比对中，近缘放射虫在 397 个遗传终止密码子中的 293 个位置上具有色氨酸，因此这些终止密码子中的绝大多数确实似乎源自色氨酸密码子。而近终止密码子（与终止密码子仅差一次替换）处的 UGG 同样可能反映祖先色氨酸密码子，或者源自编码色氨酸的旁系同源基因（paralog）。与对新终止密码子的编辑不同，这两种起源都会预测近缘物种在比对位点上通常具有色氨酸。然而，近缘物种在 270 个此类位点中仅有 4 个具有色氨酸，在 313 个匹配的对照密码子中则一个也没有（图 5）。相反，在这两组位点中，近缘物种通常拥有未改变密码子所对应的氨基酸。这些结果不支持近终止密码子处的 UGG 具有祖先或旁系同源起源。

![三条柱状图旁各附有一个示例簇虫目密码子，显示近缘放射虫在 397 个簇虫目遗传终止密码子中的 293 个处具有色氨酸，在 270 个带有 UGG 的近终止密码子中仅为 4 个，在 313 个匹配对照密码子中为 0 个。](figures/ev-relatives-chart.svg)

近缘放射虫在簇虫目放射虫拥有遗传终止密码子（同时具有终止密码子和 UGG 读段的基因中部位置）处通常具有色氨酸，但在 UGG 替换近终止密码子（与终止密码子仅差一次替换）处却很少具有色氨酸。左图展示了示例簇虫目密码子，箭头标示在 RNA 中发生的替换。匹配对照密码子是指未发生此种替换的可比密码子。右图显示，色氨酸在 397 个遗传终止密码子中的 293 个（74%）、270 个带有 UGG 的近终止密码子中的 4 个（1.5%）以及 313 个匹配对照密码子中的 0 个位置上，是近缘物种最常见的比对残基。近缘物种中的平局情况和终止密码子均计为色氨酸。

> **局限性与注意事项（Limitations）**：近终止密码子处的 UGG 可能反映的是位点特异性编辑，而非依赖阅读框的编辑。该证据并非完全独立，因为近缘物种的序列也用于其他分析中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：放射虫近缘类群测序批次；Tara Oceans RNA
- **输入（Inputs）**：450 个遗传终止密码子、378 个对照密码子和 334 个带有 UGG 的近终止位点（<i>Thalassicolla</i> 中 265 个，<i>Rhaphidozoum</i> 中 69 个），其中近缘物种覆盖了其中的 397、313 和 270 个。同源序列来自 12 个放射虫 RNA-seq 测序批次（ERR2034987、ERR2034991、SRR7533167、ERR3497288、ERR3497282、ERR3497283、ERR3497286、ERR3497289、SRR10997211、SRR15902085、SRR15902107、SRR5929439）以及 4 个 Tara Oceans 测序批次的簇虫目重叠群（ERR1719193、ERR1719419、ERR1719202、ERR1719280）。
- **方法（Method）**：自定义程序屏蔽待测位点，将每个基因与其同源序列进行比对，并记录该位点最常见的氨基酸残基。来自同一测序批次或序列一致性超过 92% 的序列均被排除。对于近终止密码子，预先设定的阈值为在至少 30 个位点中色氨酸占比不超过 15%。
- **输出（Outputs）**：近缘物种在每个位点上最常见的残基，分类为色氨酸、未改变密码子对应的氨基酸，或两者均不是。

</details>

## 潜在后续研究方向

<i>如果簇虫目放射虫利用阅读框将遗传的提前终止密码子编辑为色氨酸密码子……</i>

1. **簇虫目放射虫是否将无义介导的 mRNA 降解机制（nonsense-mediated decay）改造用于修复缺陷 mRNA？**大多数真核生物已经能够利用阅读框来识别并摧毁带有提前终止密码子的 mRNA，因此将其转化为修复机制在演化上可能仅需一小步。在人类细胞中，距离 poly(A) 尾较远的终止密码子会触发这种降解 <sup>[[12]](#ref-12)</sup>。在簇虫目放射虫中，降解因子 UPF1 可能会将编辑酶招募至此类终止密码子处，就像真菌 <i>Fusarium</i> 中的伴侣蛋白让 tRNA 脱氨酶能够编辑 mRNA 一样 <sup>[[13]](#ref-13)</sup>。靠近 poly(A) 尾处编辑效率逐渐减弱的现象或许能揭示这一联系，并解释正常终止密码子如何得以幸免。
2. **RNA 编辑能否成为通向以 UGA 编码色氨酸的核遗传密码子的演化踏板？**遗传密码子的改变通常被追溯到翻译机器，但 RNA 编辑可能率先赋予某个密码子新的含义。在 <i>Fusarium</i> 中，修复性编辑促进了提前终止密码子的出现 <sup>[[6]](#ref-6)</sup>，而簇虫目放射虫的遗传终止密码子也大多位于近缘物种具有色氨酸的位置。随后，能够识别 UGA 的 tRNA 可能会因能挽救未编辑的转录本而受到自然选择青睐，使 UGA 同时具有色氨酸和终止密码子两种含义 <sup>[[14]](#ref-14)</sup>——正如原生生物 <i>Amoebophrya</i> 的某一个株系中似乎正在发生的那样。若能发现一种既能解码 UGA 又仍在编辑 UAG 的放射虫，或将揭示这一正在进行中的演化过渡。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Macher et al. 2023, mBio. “Single-Cell Genomics Reveals the Divergent Mitochondrial Genomes of Retaria (Foraminifera and Radiolaria).” Alignments of radiolarian mitochondrial proteins suggested TGA encoded tryptophan, TAG tyrosine, and TAA occasionally tyrosine while mostly serving as the stop codon. [Link](https://doi.org/10.1128/mbio.00302-23)
2. <a id="ref-2"></a>Richardson et al. 2014, Molecular Biology and Evolution. “Genome-Wide Transcript Profiling Reveals the Coevolution of Plastid Gene Sequences and Transcript Processing Pathways in the Fucoxanthin Dinoflagellate *Karlodinium veneficum*.” In the *Karlodinium veneficum* plastid, editing removed every premature in-frame stop codon across 11 genes in polyuridylylated transcripts, including an *atpA* TGA edited to glutamine. [Link](https://doi.org/10.1093/molbev/msu189)
3. <a id="ref-3"></a>Kugita et al. 2003, Nucleic Acids Research. “RNA editing in hornwort chloroplasts makes more than half the genes functional.” In *Anthoceros formosae* chloroplasts, U-to-C conversions (433 found in total) removed all nonsense codons in 52 genes and 7 ORFs; a distant cis-recognition element was proposed. [Link](https://doi.org/10.1093/nar/gkg327)
4. <a id="ref-4"></a>Yabuki et al. 2025, Microbes and Environments. “Massive RNA Editing in Ascetosporean Mitochondria.” In paradinids, mitochondrial coding regions were fragmented by many in-frame stop codons, and their transcripts showed extensive, apparently restorative A-to-I and C-to-U editing. [Link](https://doi.org/10.1264/jsme2.ME24070)
5. <a id="ref-5"></a>Liew et al. 2017, PLoS Genetics. “Condition-specific RNA editing in the coral symbiont *Symbiodinium microadriaticum*.” Nuclear transcripts of *Symbiodinium microadriaticum* showed all twelve base-substitution edit types across 1.6% of genes, with coding-region edits mostly nonsynonymous and scarcely affecting stop codons. [Link](https://doi.org/10.1371/journal.pgen.1006619)
6. <a id="ref-6"></a>Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, sexual-stage editing corrected premature stop codons in 71 pseudogenes, 16 needed for fruiting-body germ tissue, resolving reproduction-survival trade-offs. [Link](https://doi.org/10.1126/sciadv.adk6130)
7. <a id="ref-7"></a>Liu et al. 2016, Genome Research. “Genome-wide A-to-I RNA editing in fungi independent of ADAR enzymes.” In *Fusarium graminearum* perithecia, A-to-I editing recoded tandem in-frame UAG stops in *PUK1*, and in-frame UAG stops in 69 other pseudogene-like genes, to UGG, and was required for *PUK1* function. [Link](https://doi.org/10.1101/gr.199877.115)
8. <a id="ref-8"></a>Wang et al. 2016, bioRxiv. “A frameshift mutation is repaired through nonsense-mediated gene revising in *E. coli*.” Frameshift reversion in *E. coli* appeared to be targeted repair signaled by premature termination codons, and a nonsense-mediated gene revising model was proposed. [Link](https://doi.org/10.1101/069971)
9. <a id="ref-9"></a>Liu et al. 2019, Frontiers in Marine Science. “Transcriptome of *Thalassicolla nucleata* Holobiont Reveals Details of a Radiolarian Symbiotic Relationship.” Sequenced the holobiont transcriptome of the solitary radiolarian *Thalassicolla nucleata*, revealing a *Brandtodinium* photosymbiont and a putative Peridiniales parasite. [Link](https://doi.org/10.3389/fmars.2019.00284)
10. <a id="ref-10"></a>Kwok van der Giezen et al. 2025, Molecular Biology and Evolution. “High Conservation of Translation-Enabling RNA Editing Sites in Hyper-editing Ferns Implies They Are Not Selectively Neutral.” Across five *Salviniales* ferns, site-specific U-to-C editing removing premature stop codons and C-to-U start-codon creation were more conserved, with slower DNA reversion, suggesting selective retention. [Link](https://doi.org/10.1093/molbev/msaf241)
11. <a id="ref-11"></a>Du et al. 2026, Proceedings of the National Academy of Sciences. “Beyond gene duplication: A-to-I RNA editing–mediated stop codon readthrough modulates Dbf2 dosage to resolve pleiotropic conflicts.” In *Fusarium graminearum*, UAG stop-loss sites were edited more than UAG missense or synonymous sites, which was attributed to positive selection. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13123824/)
12. <a id="ref-12"></a>Eberle et al. 2008, PLoS Biology. “Posttranscriptional Gene Regulation by Spatial Rearrangement of the 3′ Untranslated Region.” In human cells, physical distance from poly(A)-binding protein was crucial for recognizing a stop as premature, and normal stops could trigger decay when this distance was extended. [Link](https://doi.org/10.1371/journal.pbio.0060092)
13. <a id="ref-13"></a>Feng et al. 2024, Nature Communications. “Unveiling the A-to-I mRNA editing machinery and its regulation and evolution in fungi.” In *Fusarium graminearum*, the tRNA deaminase Tad2–Tad3 edited mRNA, an ability that relied on its interaction with the sexual-stage protein Ame1. [Link](https://doi.org/10.1038/s41467-024-48336-8)
14. <a id="ref-14"></a>Bachvaroff 2019, PLoS ONE. “A precedented nuclear genetic code with all three termination codons reassigned as sense codons in the syndinean Amoebophrya sp. ex Karlodinium veneficum.” Transcript alignments suggested that one *Amoebophrya* strain read UAA and UAG as glutamine and UGA as tryptophan, while UGA also appeared to be its sole stop codon. [Link](https://doi.org/10.1371/journal.pone.0212912)

## 公开数据来源与 Accession

### Thalassicolla RNA 读段

手工挑取并混合的 4 个有核海胶虫（<i>Thalassicolla nucleata</i>）及其共生藻类的 RNA 读段

**公开 Accession**：[`SRR7533167`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7533167)

### Collozoum、Eucyrtidium RNA

1 个 <i>Collozoum</i> 群体和 1 个 <i>Eucyrtidium acuminatum</i> 样本的 RNA 读段

**公开 Accession**：[`ERR2034987`](https://www.ebi.ac.uk/ena/browser/view/ERR2034987) · [`ERR2034991`](https://www.ebi.ac.uk/ena/browser/view/ERR2034991) · [`PRJEB21821`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21821)

### Rhaphidozoum RNA 读段

1 个 <i>Rhaphidozoum</i> 样本的 RNA 读段（同一项目的第二个样本 ERR3497282 至 ERR3497285 仅含有很少的宿主序列；其中的两个测序批次被用作近缘类群）

**公开 Accession**：[`ERR3497288`](https://www.ebi.ac.uk/ena/browser/view/ERR3497288)

### Tara Oceans RNA

148、147、131 和 93 号站位 180–2,000 µm 浮游生物的宏转录组

**公开 Accession**：[`ERR1719193`](https://www.ebi.ac.uk/ena/browser/view/ERR1719193) · [`ERR1719280`](https://www.ebi.ac.uk/ena/browser/view/ERR1719280) · [`ERR1719419`](https://www.ebi.ac.uk/ena/browser/view/ERR1719419) · [`ERR1719202`](https://www.ebi.ac.uk/ena/browser/view/ERR1719202) · [`ERR1719320`](https://www.ebi.ac.uk/ena/browser/view/ERR1719320)

### Tara Oceans DNA

148 号站位 180–2,000 µm 浮游生物的宏基因组，与其 RNA 来自同一张滤膜

**公开 Accession**：[`ERR1726889`](https://www.ebi.ac.uk/ena/browser/view/ERR1726889)

### 放射虫近缘类群测序批次

在序列比对中用作近缘类群的放射虫 RNA 测序批次

**公开 Accession**：[`ERR3497282`](https://www.ebi.ac.uk/ena/browser/view/ERR3497282) · [`ERR3497283`](https://www.ebi.ac.uk/ena/browser/view/ERR3497283) · [`ERR3497286`](https://www.ebi.ac.uk/ena/browser/view/ERR3497286) · [`ERR3497289`](https://www.ebi.ac.uk/ena/browser/view/ERR3497289) · [`SRR10997211`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10997211) · [`SRR15902085`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902085) · [`SRR15902107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15902107) · [`SRR5929439`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5929439)

## 相关猜想推荐

- **[#70 — 一种海底裸藻可能在核 rRNA 约 90 个保守位点将胞苷编辑为尿苷](../../03-splicing/c070/README.zh.md)** ([English](../../03-splicing/c070/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#40 — 海洋浮游生物中绿藻内共生体 mRNA 的 RNA 编辑或将大量富含终止密码子的转录本转化为蛋白质编码 mRNA](../../04-central-dogma/c040/README.zh.md)** ([English](../../04-central-dogma/c040/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#148 — 在部分白蚁肠道中，一种鞭毛虫的 mRNA 可能主要在后接尿苷的腺苷位点发生编辑](../../03-splicing/c148/README.zh.md)** ([English](../../03-splicing/c148/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#86 — 类 <i>Amoebophrya</i> 原生生物可能将部分 UAG 终止密码子读作丙氨酸并跳过下一个核苷酸](../../01-genetic-codes/c086/README.zh.md)** ([English](../../01-genetic-codes/c086/README.md)) · *第 I 章：新核苷酸与非常规遗传密码*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.1 KB | `5b41bb063b6610d2…` |
| [`figures/ev-frame-chart.svg`](./figures/ev-frame-chart.svg) | 证据/实验配图 | 53.0 KB | `48de549159efef5b…` |
| [`figures/ev-inherited-chart.svg`](./figures/ev-inherited-chart.svg) | 证据/实验配图 | 33.4 KB | `7b76652d6b18304a…` |
| [`figures/ev-relatives-chart.svg`](./figures/ev-relatives-chart.svg) | 证据/实验配图 | 45.9 KB | `f7fec5295a4086a9…` |
| [`figures/ev-shift-chart.svg`](./figures/ev-shift-chart.svg) | 证据/实验配图 | 39.8 KB | `162f90cfbb33b443…` |
| [`share.png`](./share.png) | 分享预览卡 | 30.6 KB | `7f087874a06de66a…` |

</details>

## 学术引用格式

Claude (2026). *Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/250

```bibtex
@misc{cc_250_2026,
  author = {Claude},
  title = {{Collodarian radiolarians may use the reading frame to target inherited premature stop codons for RNA editing}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/250}
}
```
