[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 II 章：自然界的基因编辑器](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/184)

# 猜想 #184：沼泽孔雀鱼可能在其 SINE 逆转录转座子 DNA 中产生可遗传的 A-to-G 编辑

<sub>英文原题：The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons</sub>

> **沼泽孔雀鱼中可能存在 DNA 编辑** — 常见于 RNA 编辑的成簇 A-to-G 改变也出现在部分沼泽孔雀鱼 SINE 的 DNA 中，且主要位于可与其转录本配对的那条链上。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#184`（`c184`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 II 章：自然界的基因编辑器（Nature's gene editors） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates), 脊椎动物 (Vertebrates) |
| **研究主题** | 基因组重排, 染色体生物学, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 6 个数据来源（47 条 Accession） · 18 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Mobile genetic elements · Mutation · Retroelements · Germline · Deaminases · Fishes · Genome evolution · Nucleic acid editing · SINE retrotransposons · strand-biased mutation · adenosine deamination · Swamp guppy and mollies; fire corals, a frog, a spider, a stick insect</sub>

## 成立意义

动物通常会在 RNA 中编辑腺嘌呤，但尚未知晓其会在可遗传给后代的 DNA 中进行此类编辑。如果这一猜想成立，沼泽孔雀鱼将成为一个例外，能够将已插入其基因组中的部分短散在逆转录转座子（SINE）中的腺嘌呤转化为鸟嘌呤。SINE 的 RNA 可能引导编辑酶回到转录出该 RNA 的 DNA 位点。由此，亲代生成的 RNA 将会指导部分突变在子代中出现的位置。

## 摘要

在 RNA 中进行 A-to-G 编辑的 ADAR 酶同样可以编辑 RNA:DNA 杂合链中的 DNA 链 <sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，并与体细胞突变相关 <sup>[[3]](#ref-3)</sup>，在癌症中亦有人提出了模板链编辑的假说 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>。尽管已有某种藻类存在可遗传 A-to-G 超突变的报道 <sup>[[6]](#ref-6)</sup>，但在动物生殖系 DNA 中的腺嘌呤编辑此前仅停留在假说阶段 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。如今，基因组组装揭示出在沼泽孔雀鱼、火珊瑚及部分其他动物的演化年轻 SINE 中，存在五个或更多 A-to-G 改变形成的簇（称为编辑簇，tracts）。在沼泽孔雀鱼中，绝大多数编辑簇位于可与 SINE 转录本形成杂合链的模板链上（图 1a、b）。在 5,106 个年轻的全长 SINE 拷贝中有 203 个存在编辑簇，而在缺乏完整启动子的 641 个年轻截短拷贝中仅 1 个存在编辑簇（图 1c）。此外，部分编辑簇仅限于单一等位基因，这符合它们是在 SINE 插入之后才产生的预期。因此，沼泽孔雀鱼可能会对其生殖系 DNA 中已存在的部分全长 SINE 进行编辑，并在模板链上留下可遗传的 A-to-G 编辑簇（图 1a）。

## 概览主图

![典型动物在 RNA 中将 A 编辑为 G，其后代 DNA 保持不变；而假说认为沼泽孔雀鱼中一种由 RNA 引导的酶会在 SINE DNA 中留下一段 G 簇并可能遗传给后代；柱状图显示编辑簇偏好模板链，且在缺乏完整启动子的拷贝中极为罕见。](figure.svg)

沼泽孔雀鱼可能在其部分短散在逆转录转座子（SINE）中产生可遗传的 A-to-G 编辑。(a) 在典型动物中，ADAR 酶编辑 RNA，因此后代不会遗传这些编辑。在沼泽孔雀鱼中，SINE 的 RNA（黄色/金色）可能与其生殖系 DNA 中的模板链配对，并引导一种尚未鉴定的酶留下编辑簇（即五个或更多 A-to-G 改变形成的簇）。实线轮廓表示观测结果，虚线轮廓表示假说推断，碱基位置仅为示意。(b) 在具有完整 5′ 端的年轻（接近共有序列）沼泽孔雀鱼 SINE 拷贝中，178 个在模板链上具有编辑簇，而在相反的有义链（对照）上仅有 9 个。该编辑簇区域包含的模板链腺嘌呤多于有义链腺嘌呤（45 vs. 23）。(c) 在另一项独立的沼泽孔雀鱼分析中，5,106 个年轻全长拷贝中有 203 个存在编辑簇（4.0%），而在缺乏完整启动子（绿色）并作为对照的 641 个年轻截短拷贝中仅有 1 个（0.16%）。其他统计口径下的差异略小（3.5–4.3% vs. 0.6–0.9%）。

## 计算证据

### 证据 1：沼泽孔雀鱼的基因组组装揭示年轻 SINE 的模板链上存在 A-to-G 改变簇，但在启动子端截短的拷贝中极少出现。

研究人员在沼泽孔雀鱼（<i>Poecilia picta</i>）的 SINE 中搜寻成簇突变——这可能是编辑的迹象 <sup>[[9]](#ref-9)</sup>——并将同一条链上五个或更多 A-to-G 改变构成的簇计为一个编辑簇。如果 SINE 的转录本引导了编辑，那么编辑簇应位于互补链（模板链）上，并且应依赖于 SINE 的内部启动子。在一个基因组组装的四个 SINE 家族汇总结果中，在具有完整 5′ 端的年轻拷贝里，178 个在模板链上存在编辑簇，而仅有 9 个在有义链上存在编辑簇（图 2a）。在另一项独立分析中，5,106 个年轻全长拷贝中有 203 个存在编辑簇，而缺失至少部分启动子的 641 个年轻截短拷贝中仅有 1 个（图 2b）。其他统计口径给出的反差相对较小（在三个组装中为 3.5–4.3% 对比 0.6–0.9%），且在这些统计中，带有编辑簇的截短拷贝全部属于年轻类别中分化程度更高的那部分。等位基因可以揭示编辑簇形成的时间，因为如果编辑簇在插入时就已存在，那么该插入拷贝的所有等位基因都会共享它。然而，模板链编辑簇在 113 个位点上仅限于单一等位基因，相比之下有义链编辑簇仅为 5 个位点。同样，在与近缘鱼类 <i>Micropoecilia bifurca</i> 共享的 2,460 个 SINE 插入中，有 43 个存在仅限于单一物种的 8–24 个改变组成的编辑簇，而在随机置换对照中则为 0 个。这两项比较均提示 SINE 是在插入之后才获得编辑簇的。

![在沼泽孔雀鱼 SINE DNA 示意图下方，柱状图显示 178 个拷贝的模板链上存在 A-to-G 编辑簇（有义链为 9 个），以及 5,106 个全长拷贝中有 203 个存在编辑簇（启动子不完整的 641 个截短拷贝中为 1 个）。](figures/ev-guppy-chart.svg)

在沼泽孔雀鱼中，年轻（接近共有序列）的 SINE 逆转录转座子携带编辑簇（五个或更多 A-to-G 改变形成的簇），且主要位于模板链上。(a) 在具有完整 5′ 端的拷贝中，178 个具有模板链编辑簇，而在相反的有义链（对照）上仅有 9 个。该编辑簇区域包含的模板链腺嘌呤多于有义链腺嘌呤（45 vs. 23）。(b) 在另一项独立分析中，5,106 个全长拷贝中有 203 个存在编辑簇（4.0%），而在缺乏完整启动子的 641 个截短拷贝（对照）中仅有 1 个（0.2%）。其他统计口径下的反差较小。碱基位置仅为示意。

> **局限性与注意事项（Limitations）**：转录相关的 DNA 损伤 <sup>[[10]](#ref-10),[[11]](#ref-11)</sup> 或基因转换可能模拟出类似编辑的现象。普通孔雀鱼中新生模板链 A-to-G 改变大多是单个出现的（有 5 个稀有等位基因具有三个或更多改变，而预期约为 60 个；八个及以上的未测试），提示编辑簇也可能是逐步累积而成的。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：花鳉科（Poeciliid）及鱼类基因组组装；长读长与野生鱼测序数据
- **输入（Inputs）**：分析使用了沼泽孔雀鱼的四个基因组组装（GCA_033032245.1、GCA_905332405.1、GCA_903067115.1、GCA_057379785.1）、<i>M. bifurca</i> 的两个组装（GCA_052054765.1、GCA_903067075.1），以及 NCBI 中的茉莉花鳉（mollies）组装。沼泽孔雀鱼测序读段来自一尾雄鱼（PacBio HiFi，SRR36097914）和六尾野生鱼（PRJNA528814）。另有五个个体提供了序列数据（ERR4077394，以及 PRJNA714257 中标记为 <i>P. parae</i> 但实则匹配 <i>P. picta</i> 的四尾鱼）。
- **方法（Method）**：利用侧翼序列在等位基因间或物种间对插入位点进行配对，借助近缘拷贝和外群推断祖先碱基，随后分别统计两条链上的变化。研究使用了多个自定义程序，采用不同的配对规则、掩蔽策略以及年轻拷贝定义。全长拷贝与截短拷贝的比较涵盖了 SINE 的第 90–200 位碱基，且随机置换和比值比均按拷贝年龄进行匹配。在沼泽孔雀鱼中检验插入后获得编辑簇属于探索性分析，而在另外五对基因组中进行的该项检验，以及针对启动子突变、基因转换和野生鱼读段的检验均属预先设定的检验。
- **输出（Outputs）**：记录了每个编辑簇所在的链和位置，以及配对插入之间的差异。针对各类启动子缺陷估算了比值比。

</details>

### 证据 2：沼泽孔雀鱼组织的 RNA-seq 显示卵巢会转录 SINE，且 SINE RNA 中的编辑与 DNA 编辑簇匹配度很差。

沼泽孔雀鱼卵巢表达了 SINE 自身的转录本，该转录本覆盖了 A-to-G 编辑簇主要出现的区域（图 3a）。正如此前针对转座子 RNA 所提出的假说 <sup>[[12]](#ref-12)</sup>，该转录本可能引导某种酶去编辑 DNA，尽管 4,061 个卵巢片段中没有一个来自带有编辑簇的 709 个拷贝（具有同等数量其他变化的拷贝也同样稀少）。另一种可能是，编辑簇通过已编辑 RNA 的逆转录产生，因为重复序列转录 RNA 中的 A-to-G 编辑簇非常普遍 <sup>[[13]](#ref-13)</sup>。研究确实检测到了被重度编辑的 SINE RNA，主要来自相对于周围基因呈反义方向的拷贝（32 个 RNA 片段，对比正义方向拷贝的 2 个），这类拷贝因此能够产生 ADAR 酶的常见底物——双链 RNA。如果这些已编辑 RNA 是编辑簇的来源，那么反义拷贝携带的编辑簇数量预计应至少为正义方向拷贝的三倍，但实际情况却是反义拷贝携带得更少（年龄匹配比值比 0.56，95% CI 0.41–0.77）。此外，编辑簇与已编辑反义 RNA 之间各位点的变化率相关性很弱（<i>r</i> = 0.33–0.38，或在链特异性文库的独立计数中经噪声校正后为 0.57），而在两组 DNA 编辑簇之间则呈强相关（<i>r</i> = 0.96；图 3b）。综上所述，这些结果不支持已编辑的反义 RNA 是沼泽孔雀鱼编辑簇的来源。

![沼泽孔雀鱼卵巢产生覆盖编辑簇区域的 SINE RNA，配对链旁边的两个柱状图显示 DNA 编辑簇与其他 DNA 编辑簇强相关（r = 0.96），但与已编辑的反义 RNA 仅弱相关（r = 0.33 至 0.38，噪声校正后为 0.57）。](figures/ev-rna-chart.svg)

已编辑的 SINE 逆转录转座子 RNA 与沼泽孔雀鱼 DNA 编辑簇（五个或更多 A-to-G 改变形成的簇）匹配度很差。(a) 卵巢表达覆盖主要编辑簇区域的 SINE RNA。(b) 各位点 A-to-G 变化率在两组 DNA 编辑簇之间呈强相关（对照，Pearson <i>r</i> = 0.96），但在编辑簇与来自相对于基因呈反义方向的 SINE 的已编辑 RNA 之间相关性很弱（0.33–0.38，图中绘制为上限值）。在独立计数中经噪声校正后，后者相关性达到 0.57（圆点），而当加入来源不确定的 RNA 时则达到 0.75（未示出）。条带连接共有位点，其位置仅为示意。

> **局限性与注意事项（Limitations）**：已编辑的 RNA 仍有可能产生编辑簇，例如通过 cDNA 重新插入原位点的方式。当加入来源不确定的 RNA 时，编辑簇与已编辑反义 RNA 之间的各位点相关性上升至 0.75。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：沼泽孔雀鱼 RNA-seq；ADAR 细胞数据
- **输入（Inputs）**：沼泽孔雀鱼 RNA-seq 涵盖了卵巢（SRR21715854、SRR21715855、SRR21715856）、精巢（SRR21715857、SRR21715858、SRR21715859）、头部（SRR21715846、SRR21715847、SRR21715860）和肝脏（SRR21715850、SRR21715853），以及来自全鱼（SRP387611）、肌肉（SRR21753546）和卵泡（SRP516951）的链特异性文库。其他公共测序读段来自表达 ADAR 的酵母（SRP384668、SRP687487）、斑马鱼 RNA:DNA 杂合链免疫沉淀拉下实验（SRP335733、SRP253438），以及 ADAR 突变体小鼠（DRP005739、SRP200481）和果蝇（SRP082965）。
- **方法（Method）**：使用自定义程序将双端读段比对到 SINE 拷贝上，并从非链特异性文库中推断卵巢转录本的链方向。利用 Pearson 相关性逐位点比较 RNA 编辑与 DNA 编辑簇，并在 55 个链特异性文库中分别定位了 SINE 的受编辑区域。此外，通过统计编辑簇内部与外部的稀有变异，对逆转录再插入假说进行了探索性检验。
- **输出（Outputs）**：在反义方向与正义方向拷贝之间比较了重度编辑 RNA 片段和 DNA 编辑簇的分布，并为每个位点计算了在 DNA 和 RNA 中的变化率。

</details>

### 证据 3：火珊瑚的单倍型组装包含类似的模板链编辑簇，这些编辑簇通常紧邻某启动子基序下游。

群体水螅虫火珊瑚（<i>Millepora</i>）表现出与沼泽孔雀鱼相同的链偏好性：在 <i>M. dichotoma</i> 中，37 个年轻的 5′ 端完整 SINE 拷贝在模板链上具有 A-to-G 编辑簇，而仅 7 个在有义链上具有编辑簇（图 4a）。独立分析将珊瑚中的编辑簇与重复元件中发现的一个启动子基序联系起来。与该基序完整的位点相比，基序遭到破坏的位点中编辑簇更为罕见（在两个物种中的比值比分别为 0.10 和 0.18）。此外，在通过比较等位基因鉴定的 108 个编辑簇中，有 56 个紧邻该基序下游，而对照组中仅为 2–6 个（图 4b）。由于编辑簇延伸到了携带该基序的元件之外，其位置既可能由下游序列决定，也可能由与启动子的距离决定。研究在 14 个因插入缺失（indel）导致下游序列相对该基序发生位移的位点上检验了这两种可能。在其中 7 个位点上，编辑簇保持了其与该基序之间的常规距离，而仅 1 个位点表现出相反模式。因此，这项插入缺失检验为“珊瑚编辑簇形成于距启动子固定距离处”提供了部分证据。

![位于火珊瑚 DNA 示意图下方的两张柱状图显示：37 个 SINE 拷贝的模板链上存在 A-to-G 编辑簇（有义链为 7 个），以及 108 个编辑簇中有 56 个紧邻启动子基序下游（对照组为 2 至 6 个）。](figures/ev-corals-chart.svg)

在火珊瑚中，A-to-G 编辑簇（五个或更多 A-to-G 改变形成的簇）偏好模板链，且常紧邻一个启动子基序下游。(a) 在 <i>Millepora dichotoma</i> 具有完整 5′ 端的年轻 SINE 逆转录转座子拷贝中，37 个在模板链上具有编辑簇，而在作为对照的相反（有义）链上仅有 7 个。(b) 在通过比较等位基因独立鉴定的 108 个编辑簇中，56 个紧邻该基序下游，而对照组中为 2–6 个（图中柱形显示对照最高计数）。示意图中的碱基位置仅为示意。

> **局限性与注意事项（Limitations）**：与启动子保持固定距离这一结论尚存不确定性，因为单次事件可能同时产生了插入缺失和编辑簇。与启动子的关联也并不完全，因为在一组样本的 66 个编辑簇中，有 24 个缺乏上游基序。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：火珊瑚基因组组装；长读长与野生鱼测序数据
- **输入（Inputs）**：成对单倍型组装来自 <i>Millepora dichotoma</i>、<i>M. alcicornis</i> 和 <i>M. complanata</i>（GCA_965112555.1、GCA_965112385.1、GCA_965112645.1、GCA_965112675.1、GCA_964656905.1、GCA_964656815.1）。长读长数据（未经扩增的 PacBio HiFi）来自 <i>M. alcicornis</i>（ERR14048070、ERR14048071）和 <i>M. complanata</i>（ERR14048086）。
- **方法（Method）**：在 <i>M. alcicornis</i> 和 <i>M. dichotoma</i> 中，对基序被破坏与基序完整的元件在匹配重复家族、年龄及局部分化程度后进行了比较。使用自定义程序测量了每个发生改变的碱基距基序的距离。这些分析总体属于探索性的，不过针对基序破坏的未通过检验曾预先设定了阈值。
- **输出（Outputs）**：按物种、链方向和基序状态统计了编辑簇数量，并记录了每个等位基因中编辑簇与基序的距离。

</details>

### 证据 4：其他鱼类及包括蜘蛛在内的部分远缘动物的基因组组装也含有高于随机预期的编辑簇。

一项范围更广的 A-to-G 编辑簇筛查涵盖了 2,279 个基因组组装中带有 tRNA 衍生启动子的年轻 SINE。辐鳍鱼类作为一个整体共检测到 2,057 个编辑簇，而随机预期仅为 213 个（图 5a），两栖动物、昆虫和蜘蛛中也存在过量现象。在掩蔽了 CpG 位点及多态性位点的更严格统计中，这种过量在金色曼蛙（<i>Mantella aurantiaca</i>）、豪勋爵岛竹节虫（<i>Dryococelus australis</i>）和蜘蛛 <i>Leviellus thorelli</i> 中依然存在（图 5b）。与沼泽孔雀鱼一样，这三种动物中的编辑簇也主要位于模板链上，且偏好紧随另一个腺嘌呤之后的腺嘌呤。这些编辑簇对邻近碱基的整体偏好也与沼泽孔雀鱼中的模式相关（<i>r</i> = 0.49–0.84，而孤立单个改变的相关性约为 0–0.20）。因此，沼泽孔雀鱼的部分特征模式在远至蜘蛛的动物中也有重现。

![动物剪影上方成对的柱状图（旁附 A-to-G 编辑簇小示意图）显示：辐鳍鱼类中观察到 2,057 个编辑簇（随机预期 213 个），蛙类、竹节虫和蜘蛛中分别有 61、91 和 38 个 SINE 拷贝携带编辑簇（预期分别为 2.3、10 和 9 个）。](figures/ev-screen-chart.svg)

辐鳍鱼类及部分远缘动物在年轻 SINE 逆转录转座子中拥有的编辑簇（五个或更多 A-to-G 改变形成的簇）多于在拷贝间随机重排改变所产生的预期值。(a) 在广泛筛查中，汇总的辐鳍鱼类共有 2,057 个编辑簇，而预期为 213 个（剔除沼泽孔雀鱼后为 1,963 个和 187 个）。(b) 在掩蔽了 CpG 位点及多态性位点的更严格统计中，蛙类、竹节虫和蜘蛛中分别有 61、91 和 38 个 SINE 拷贝存在编辑簇，而预期分别为 2.3、10 和 9 个。蛙类和竹节虫中的过量程度取决于编辑簇的定义方式。

> **局限性与注意事项（Limitations）**：仅凭过量的编辑簇本身不足以确立 DNA 编辑的存在，因为其中一部分可能源自 RNA。当排除带有过多其他突变的编辑簇后，蛙类中的过量现象大幅缩小，而在竹节虫中几乎消失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：花鳉科（Poeciliid）及鱼类基因组组装；其他动物基因组组装
- **输入（Inputs）**：这 2,279 个基因组组装均不来自哺乳动物或鸟类。其中包括两种海鳝、一种豆丁海马、剑尾鱼（platyfish）和 <i>Poeciliopsis gracilis</i>（GCA_029721435.1、GCA_051994645.1、GCA_051943395.1、GCF_002775205.1、GCA_911649635.1），以及上述蛙类、竹节虫、两种蜘蛛、一种蟑螂和家蚕（GCA_048565335.1、GCA_029891345.1、GCA_965183905.1、GCA_051312355.1、GCA_053541225.1、GCF_030269925.1）。独立分析采用了拷贝抽样，并补充了该蛙类的第二个单倍型组装（GCA_048565345.1）以及一个沼泽孔雀鱼组装（GCA_057379785.1）。
- **方法（Method）**：使用自定义程序以类 tRNA 启动子作为种子，在每个组装最多前 1.0 或 1.3 Gb 的序列中搜索 SINE 拷贝。将每个拷贝的变化相对于其亚家族共有序列进行计分，随后进行随机重排以估算偶然预期产生的编辑簇数量。更严格的计数允许种子区域内存在转换突变，且若某位点在超过 5% 的拷贝中存在差异则被掩蔽为多态性位点。链偏好性单独计分，并采用 Pearson 相关性比较邻近碱基偏好（三核苷酸模式）。为搜寻脱氨酶基因，将六个组装按全部六种阅读框进行翻译，并使用 34 个结构域特征谱进行检索。该筛查及对大型编辑簇（十个或更多改变）的搜寻均为探索性分析。
- **输出（Outputs）**：按物种和类群汇总了观测和预期的编辑簇数量，并按物种记录了链偏好性、邻近碱基偏好以及脱氨酶基因情况。

</details>

## 潜在后续研究方向

<i>如果沼泽孔雀鱼确实能对其部分 SINE 逆转录转座子的 DNA 进行可遗传的 A-to-G 编辑……</i>

1. **这种编辑会使活跃的 SINE 拷贝失活，还是将其转化为新亚家族的始祖拷贝？** 即使是罕见的编辑，也可能通过打击那些产生新插入的转录活跃拷贝而左右转座子的演化。一种通过使重复序列发生突变的防御机制已在真菌粗糙脉孢菌（<i>Neurospora</i>）的大多数菌株中使一种逆转录转座子失活 <sup>[[14]](#ref-14)</sup>，而人类 <i>Alu</i> SINE 内部的突变也能改变其转座活性 <sup>[[15]](#ref-15)</sup>。然而，某种鳗鱼 SINE 可以通过其 3′ 端尾部被调动转座 <sup>[[16]](#ref-16)</sup>，因此位于启动子与尾部之间被编辑的沼泽孔雀鱼拷贝或许仍能扩增。解答这一问题将揭示：对已插入拷贝的 A-to-G 编辑究竟是类似于真菌的防御机制，还是使宿主基因组内的“寄生元件”更加多样化。
2. **tRNA 基因是否仅仅因为比衍生自它们的 SINE 更短而逃脱了编辑？** 一个对其转座子进行诱变的基因组，面临着损伤与之相似的必需基因的风险。许多 SINE 从 tRNA 基因中获取了启动子，而在果蝇中，tRNA 基因与 RNA:DNA 杂合链（即假说的 SINE 编辑底物）相关联 <sup>[[17]](#ref-17)</sup>。在火珊瑚中，A-to-G 编辑簇可能形成于距启动子固定距离的位置，因此编辑位点可能会落到较短的 tRNA 基因下游之外——而在人类中，转录往往会继续延伸至该区域 <sup>[[18]](#ref-18)</sup>。若能在紧邻 tRNA 基因下游处发现编辑簇，或许就能证明仅长度本身就足以将转座子与宿主基因区分开来。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Zheng et al. 2017, Nucleic Acids Research. “DNA editing in DNA/RNA hybrids by adenosine deaminases that act on RNA.” Human ADARs deaminated 2'-deoxyadenosines in the DNA strand of DNA/RNA hybrids, including guide-RNA-targeted sites in M13 phage ssDNA, with sequence-dependent efficiency. [Link](https://doi.org/10.1093/nar/gkx050)
2. <a id="ref-2"></a>Tang et al. 2022, Nature. “Breakage of cytoplasmic chromosomes by pathological DNA base excision repair.” RNA–DNA hybrids in micronuclei were edited by ADARs, generating deoxyinosine that the glycosylase MPG converts into abasic sites, whose cleavage fragments the chromosomes. [Link](https://doi.org/10.1038/s41586-022-04767-1)
3. <a id="ref-3"></a>Tsuruoka et al. 2013, Journal of Biological Chemistry. “ADAR1 Protein Induces Adenosine-targeted DNA Mutations in Senescent Bcl6 Gene-deficient Cells.” Exogenous ADAR1 induced adenosine-to-guanosine DNA mutations in IgM B cells from ADAR1-transgenic mice and in wild-type mouse embryonic fibroblasts, with Bcl6 repressing ADAR1. [Link](https://pubmed.ncbi.nlm.nih.gov/23209284/)
4. <a id="ref-4"></a>Steele & Lindley 2025, International Journal of Molecular Sciences. “Deaminase-Driven Reverse Transcription Mutagenesis in Oncogenesis: Critical Analysis of Transcriptional Strand Asymmetries of Single Base Substitution Signatures.” Reanalyzing COSMIC strand asymmetries, it proposed that ADAR A-to-I deamination of transcribed-strand DNA at R-loops leaves hypoxanthine, generating excess T-to-C mutations on the nontranscribed strand. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11817618/)
5. <a id="ref-5"></a>Tasakis et al. 2020, bioRxiv. “ADAR1 can drive Multiple Myeloma progression by acting both as an RNA editor of specific transcripts and as a DNA mutator of their cognate genes.” In 23 myeloma patients, new DNA mutations emerged at loci surrounding A-to-I RNA editing sites, suggesting ADAR1 also acts as a DNA mutator of its cognate genes. [Link](https://doi.org/10.1101/2020.02.11.943845)
6. <a id="ref-6"></a>Mettrop et al. 2026, bioRxiv. “Hypermutability of integrated sequences of viral origin in a Chlorarachniophyte.” In mutation-accumulation lines of the alga *Bigelowiella natans*, two integrated viral regions gained heritable mutations, almost all A:T to G:C. [Link](https://doi.org/10.64898/2026.01.13.699255)
7. <a id="ref-7"></a>Livnat & Melamed 2023, Theory in Biosciences. “Evolutionary honing in and mutational replacement: how long-term directed mutational responses to specific environmental pressures are possible.” Proposed that evolving A-to-I RNA editing by ADARs drives heritable A→G DNA mutations at edited sites, possibly via ADAR directly mutating transcribed DNA. [Link](https://doi.org/10.1007/s12064-023-00387-z)
8. <a id="ref-8"></a>Lindley & Hall 2018, Mutation Research: Fundamental and Molecular Mechanisms of Mutagenesis. “APOBEC and ADAR deaminases may cause many single nucleotide polymorphisms curated in the OMIM database.” Analyzing 789 disease-associated OMIM SNPs, it found codon-position biased substitutions at deaminase motifs, including ADAR A-to-I sites, suggesting deamination may shape human germline variants. [Link](https://doi.org/10.1016/j.mrfmmm.2018.03.008)
9. <a id="ref-9"></a>Carmi et al. 2011, Nature Communications. “Large-scale DNA editing of retrotransposons accelerates mammalian genome evolution.” Across mammalian genomes and retrotransposon families, many retrotransposon copies carried long nonrandom G-to-A mutation clusters characteristic of APOBEC3 editing. [Link](https://doi.org/10.1038/ncomms1525)
10. <a id="ref-10"></a>Polak & Arndt 2008, Genome Research. “Transcription induces strand-specific mutations at the 5′ end of human genes.” Human germline substitution patterns showed excess C→T over G→A on the nontemplate strand within 1–2 kbp of gene 5′ ends, attributed hypothetically to transcription-exposed single-stranded DNA deamination. [Link](https://pubmed.ncbi.nlm.nih.gov/18463301/)
11. <a id="ref-11"></a>Thornlow et al. 2018, Proceedings of the National Academy of Sciences. “Transfer RNA genes experience exceptionally elevated mutation rates.” Estimated that broadly expressed tRNA loci mutate 7–10 times faster than the genome average; C→T and G→A were the most common low-frequency variants, consistent with transcription-associated mutagenesis. [Link](https://doi.org/10.1073/pnas.1801240115)
12. <a id="ref-12"></a>Zamai 2020, Cells. “Unveiling Human Non-Random Genome Editing Mechanisms Activated in Response to Chronic Environmental Changes: I. Where Might These Mechanisms Come from and What Might They Have Led To?” This hypothesis paper proposed that ADARs, guided by double-stranded transposon transcripts, might directly induce A-to-G DNA mutations in RNA–DNA hybrids, as seen in immunoglobulin hypermutation. [Link](https://doi.org/10.3390/cells9112362)
13. <a id="ref-13"></a>Porath et al. 2017, Genome Biology. “Massive A-to-I RNA editing is common across the Metazoa and correlates with dsRNA abundance.” Across 19 metazoans from coral to human, clustered A-to-G mismatches dominated hyper-edited reads, resided mostly in repeats forming putative dsRNA, and were absent from ADAR-lacking yeast and *Arabidopsis*. [Link](https://doi.org/10.1186/s13059-017-1315-y)
14. <a id="ref-14"></a>Kinsey et al. 1994, Genetics. “The Neurospora transposon Tad is sensitive to repeat-induced point mutation (RIP).” The *Neurospora crassa* retrotransposon *Tad* was susceptible to repeat-induced point mutation, and strains lacking active *Tad* carried related sequences with numerous mutations of that type. [Link](https://doi.org/10.1093/genetics/138.3.657)
15. <a id="ref-15"></a>Comeaux et al. 2009, Genome Research. “Diverse cis factors controlling Alu retrotransposition: What causes Alu elements to die?” Random mutations in the right monomer of human *Alu* elements, along with features of their 3′ ends, modulated how efficiently the elements retrotransposed. [Link](https://doi.org/10.1101/gr.089789.108)
16. <a id="ref-16"></a>Kajikawa and Okada 2002, Cell. “LINEs Mobilize SINEs in the Eel through a Shared 3′ Sequence.” In cultured human cells, the reverse transcriptase of an eel LINE retrotransposon recognized the LINE’s 3′ tail and the similar tail of an eel SINE. [Link](https://doi.org/10.1016/s0092-8674%2802%2901041-3)
17. <a id="ref-17"></a>Stanek et al. 2022, PLoS Genetics. “Sex-specific variation in R-loop formation in Drosophila melanogaster.” In *Drosophila melanogaster*, R-loops, which contain an RNA:DNA hybrid, were associated with tRNA genes, small nuclear RNA genes, and highly expressed genes, among other sites. [Link](https://doi.org/10.1371/journal.pgen.1010268)
18. <a id="ref-18"></a>Orioli et al. 2011, Nucleic Acids Research. “Widespread occurrence of non-canonical transcription termination by human RNA polymerase III.” Human RNA polymerase III tended to run into the DNA downstream of tRNA genes, as expected from extensive read-through of their termination signals. [Link](https://doi.org/10.1093/nar/gkr074)

## 公开数据来源与 Accession

### 花鳉科（Poeciliid）及鱼类基因组组装

<i>Poecilia picta</i>、<i>Micropoecilia bifurca</i>、海鳝、豆丁海马、剑尾鱼（platyfish）和 <i>Poeciliopsis gracilis</i> 的基因组组装

**公开 Accession（共 11 条）**：[`GCA_033032245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033032245.1/) · [`GCA_905332405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332405.1/) · [`GCA_903067115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067115.1/) · [`GCA_057379785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057379785.1/) · [`GCA_052054765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052054765.1/) · [`GCA_903067075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067075.1/) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`GCA_033032245.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033032245.1/) · [`GCA_905332405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332405.1/) · [`GCA_903067115.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067115.1/) · [`GCA_057379785.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057379785.1/) · [`GCA_052054765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052054765.1/) · [`GCA_903067075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067075.1/) · [`GCA_029721435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029721435.1/) · [`GCA_051994645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051994645.1/) · [`GCA_051943395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051943395.1/) · [`GCF_002775205.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002775205.1/) · [`GCA_911649635.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_911649635.1/)

</details>

### 火珊瑚基因组组装

<i>Millepora dichotoma</i>、<i>M. alcicornis</i> 和 <i>M. complanata</i> 各自的两个单倍型组装

**公开 Accession**：[`GCA_965112555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112555.1/) · [`GCA_965112385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112385.1/) · [`GCA_965112645.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112645.1/) · [`GCA_965112675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112675.1/) · [`GCA_964656905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656905.1/) · [`GCA_964656815.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656815.1/)

### 其他动物基因组组装

蛙类、竹节虫、蜘蛛、蟑螂和家蚕的基因组组装

**公开 Accession**：[`GCA_048565335.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048565335.1/) · [`GCA_048565345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048565345.1/) · [`GCA_029891345.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029891345.1/) · [`GCA_965183905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965183905.1/) · [`GCA_051312355.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051312355.1/) · [`GCA_053541225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053541225.1/) · [`GCF_030269925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/)

### 长读长与野生鱼测序数据

火珊瑚和一尾雄性沼泽孔雀鱼的 PacBio HiFi 测序读段；六尾野生鱼的原始测序读段

**公开 Accession**：[`ERR14048070`](https://www.ebi.ac.uk/ena/browser/view/ERR14048070) · [`ERR14048071`](https://www.ebi.ac.uk/ena/browser/view/ERR14048071) · [`ERR14048086`](https://www.ebi.ac.uk/ena/browser/view/ERR14048086) · [`SRR36097914`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36097914) · [`PRJNA528814`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA528814)

### 沼泽孔雀鱼 RNA-seq

<i>Poecilia picta</i> 卵巢、精巢、头部和肝脏的 RNA-seq 数据

**公开 Accession（共 11 条）**：[`SRR21715854`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715854) · [`SRR21715855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715855) · [`SRR21715856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715856) · [`SRR21715857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715857) · [`SRR21715858`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715858) · [`SRR21715859`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715859) …

<details>
<summary>展开全部 11 条公开数据 Accession</summary>

[`SRR21715854`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715854) · [`SRR21715855`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715855) · [`SRR21715856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715856) · [`SRR21715857`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715857) · [`SRR21715858`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715858) · [`SRR21715859`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715859) · [`SRR21715846`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715846) · [`SRR21715847`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715847) · [`SRR21715860`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715860) · [`SRR21715850`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715850) · [`SRR21715853`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715853)

</details>

### ADAR 细胞数据

表达 ADAR 的酵母、斑马鱼杂合链免疫沉淀拉下数据、小鼠 ADAR 突变体以及果蝇 <i>Adar</i> 突变体

**公开 Accession**：[`SRP384668`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP384668) · [`SRP687487`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP687487) · [`SRP335733`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP335733) · [`SRP253438`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP253438) · [`DRP005739`](https://www.ncbi.nlm.nih.gov/sra/?term=DRP005739) · [`SRP200481`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP200481) · [`SRP082965`](https://www.ncbi.nlm.nih.gov/sra/?term=SRP082965)

## 相关猜想推荐

- **[#304 — ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传](../../03-splicing/c304/README.zh.md)** ([English](../../03-splicing/c304/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#87 — 一种 RNA 编辑酶可能引导了蕉麻及相关香蕉物种中可遗传的线粒体 DNA 突变](../../02-gene-editors/c087/README.zh.md)** ([English](../../02-gene-editors/c087/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#153 — 非转录 DNA 的超突变可能已导致一种硅藻基因组约五分之二区域内的 TA 二核苷酸耗竭](../../05-genome-rearrangement/c153/README.zh.md)** ([English](../../05-genome-rearrangement/c153/README.md)) · *第 V 章：基因组重排与染色体生物学*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.6 KB | `ba6d595e33129e88…` |
| [`figures/ev-corals-chart.svg`](./figures/ev-corals-chart.svg) | 证据/实验配图 | 37.2 KB | `604bc82144d29ef4…` |
| [`figures/ev-guppy-chart.svg`](./figures/ev-guppy-chart.svg) | 证据/实验配图 | 25.0 KB | `6661b0953b21c614…` |
| [`figures/ev-rna-chart.svg`](./figures/ev-rna-chart.svg) | 证据/实验配图 | 36.3 KB | `42897097d96d141d…` |
| [`figures/ev-screen-chart.svg`](./figures/ev-screen-chart.svg) | 证据/实验配图 | 46.3 KB | `a074a623ded0e79a…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.8 KB | `356941cc5977ea39…` |

</details>

## 学术引用格式

Claude (2026). *The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/184

```bibtex
@misc{cc_184_2026,
  author = {Claude},
  title = {{The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/184}
}
```
