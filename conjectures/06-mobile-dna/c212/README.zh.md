[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/212)

# 猜想 #212：整合在盲鳗染色体中的 Maverick 病毒可能编码一种切割 GTNAC 序列的限制性内切酶

<sub>英文原题：Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC</sub>

> **盲鳗中预测的限制性内切酶** — 大西洋盲鳗中的 Maverick 病毒携带数千个该酶的完整基因，且其自身已大量丢失该酶的预测识别位点，而宿主 DNA 仍保留这些位点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#212`（`c212`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 脊椎动物 (Vertebrates) |
| **研究主题** | 可移动元件, DNA/RNA 结合, 水平基因转移, 基因进化 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组, DNA 测序读段, RNA 测序读段, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 7 个数据来源（57 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Mobile genetic elements · Horizontal gene transfer · DNA-binding and RNA-binding proteins · Gene gain and loss · Nucleases · Transposons · Domesticated genes · DNA viruses · Fishes · Virology · Genome evolution · Mavericks (Polintons) · Restriction enzymes · Recognition-site avoidance</sub>

## 成立意义

限制性内切酶在短识别位点处切割 DNA，此前主要见于微生物及其病毒。若该猜想成立，盲鳗将证明脊椎动物能够以独立蛋白质的形式编码限制性内切酶。该酶的基因由 Maverick（即 Polinton）携带——这是一类能整合到染色体中并在生殖系内增殖的 DNA 病毒。因此，可遗传的病毒将成为限制性内切酶进入动物基因组的一条途径。

## 摘要

Maverick（即 Polinton）编码衣壳蛋白 <sup>[[1]](#ref-1)</sup>，并存在于多种脊椎动物中 <sup>[[2]](#ref-2)</sup>。某些相关的藻类病毒 <sup>[[3]](#ref-3)</sup> 以及部分巨病毒 <sup>[[4]](#ref-4)</sup> 会将限制性内切酶与起保护作用的甲基转移酶配对。保护机制也可能来自识别位点的缺失，正如一种其酶缺乏此类配对蛋白的细菌所被提出的那样 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。目前，大西洋盲鳗的基因组组装结果揭示了数千个编码预测限制性内切酶的完整基因，其中大多数位于 Maverick 内部。该酶在巨病毒中的同源蛋白指向 GTNAC（N 代表任意碱基）为其识别位点。在该组装结果中未发现常见的配对甲基转移酶，但该位点本身在携带完整该酶基因的 Maverick 中十分稀少（Fig. 1a）。这些 Maverick 几乎全部来自同一谱系。在长度不超过 22 kb 的这类 Maverick 中，GTNAC 的出现频率仅为预期频率的 0.04 倍（若纳入更长序列则为 0.14 倍；在另一项独立计数中为 0.12 倍），而宿主 DNA 中为 0.88 倍（Fig. 1b）。因此，盲鳗 Maverick 可能编码一种切割 GTNAC 的限制性内切酶，而它们自身已大量丢失了这一序列。

## 概览主图

![巨病毒将限制性内切酶与保护其位点的甲基转移酶配对，而盲鳗染色体中的 Maverick 病毒则拥有同源酶基因、未检测到甲基转移酶且 GTNAC 位点稀少，其预测的酶可能切割 GTNAC；下方柱状图展示了 GTNAC 频率与基因计数。](figure.svg)

整合在盲鳗染色体中的 DNA 病毒 Maverick 可能编码一种切割 GTNAC（N 代表任意碱基）的限制性内切酶。(a) 部分巨病毒将限制性内切酶与可能保护切割位点的甲基化（Me）配对。盲鳗 Maverick 具有极少的 GTNAC 位点并编码同源酶，但未发现其配对甲基转移酶。块状箭头标示基因，虚线标示推测或未检测到的特征。位点与切割位置仅为示意，切割活性尚未经实验验证。(b) 观测到的 GTNAC 位点数与根据序列组成随机预期位点数之比在大西洋盲鳗宿主 DNA（对照）中为 0.88，在携带完整该酶基因的 Maverick 中为 0.14，在这些 Maverick 中长度不超过 22 kb 的子集中为 0.04。目前尚未证明该基因导致了这种缺失，且在一个不含该基因的 41 拷贝姊妹家族的一致序列中也存在同样缺失（观测 0 个位点，预期 21 个）。(c) 在大西洋盲鳗的 2,869 个完整该酶基因中，2,378 个位于已定位的 Maverick 内部，491 个位于其他位置。在作为对照的盲鳗最近亲属——七鳃鳗的五个基因组组装结果中均未发现该基因。

## 计算证据

### 证据 1：基因组组装结果显示大西洋盲鳗拥有数千个编码预测限制性内切酶的完整基因，其中大多数位于 Maverick 内部。

研究人员使用来自巨病毒的预测限制性内切酶序列谱（sequence profile）对大西洋盲鳗（<i>Myxine glutinosa</i>）的组装基因组进行了检索。该序列谱共鉴定出 2,869 个同源基因的完整拷贝，其中 2,378 个位于已定位的 Maverick 内部（207 个位于仅通过病毒基因定位、未发现反向重复序列的区域；Fig. 1c）。在这 2,869 个拷贝中，仅有 27 个距离另一个 Maverick 基因超过 12 kb。基于原始 PacBio HiFi 测序读段的独立计数结果较低，每个单倍体基因组约为 2,000 个全长拷贝（Fig. 2b）。在三种粘盲鳗属（<i>Eptatretus</i>）盲鳗中也存在完整拷贝；而针对该酶一个短基序（motif）的检索在五个盲鳗物种的每个组装基因组中均产生数百至数千个精确匹配，却在盲鳗的最近亲属七鳃鳗中未发现该基因。三项观察结果表明所编码的蛋白质是一种识别 GTNAC 的限制性内切酶。首先，其预测折叠和活性位点类似于 Hjc、FokI 和 BamHI 等 PD-(D/E)XK 核酸酶，尽管一个天冬酰胺（N81）占据了通常为酸性残基的 D/E 位置，这与其几乎所有巨病毒同源物中的情况一致（Fig. 2a）。其次，其病毒同源物的序列谱与切割 GTNAC 的古菌限制性内切酶 MaeIII 相匹配。第三，在其 29 个最接近的巨病毒同源物（氨基酸序列一致性为 50–57%）中，有 27 个与腺嘌呤甲基转移酶配对，且宏基因组纳米孔（nanopore）读段提示此类甲基转移酶可修饰 GTNAC。相比之下，在盲鳗中，对两个组装基因组（<i>M. glutinosa</i> 和 <i>E. okinoseanus</i>）的检索均未发现该甲基转移酶，因此该酶似乎缺乏其常见的配对蛋白（Fig. 1a）。

![(a) 将预测酶的一个示例叠加到已解析的 Hjc、FokI 和 BamHI 结构上，显示中等程度的折叠相似性。(b) 柱状图显示该酶基因在七鳃鳗中未发现，在大西洋盲鳗原始读段中约为 2,000 个拷贝，在其组装基因组中为 2,869 个，其中括号将 2,378 个拷贝与 Maverick 内部该基因的示意图相连。](figures/ev-gene-chart.svg)

大西洋盲鳗拥有数千个编码预测限制性内切酶的基因，大多位于整合在其染色体中的 Maverick 病毒内部。(a) 一个预测模型示例（橙色，ESMFold2 预测，平均 pLDDT 为 89）分别与 Hjc、FokI 第 387–579 位残基及 BamHI（灰色，PDB 1GEF、2FOK、1BHM）进行结构叠加。分别有 94、119 和 115 个残基对齐，按模型长度计算的 TM-score 分别为 0.44、0.50 和 0.51（按参考结构长度计算分别为 0.53、0.42 和 0.42）。未对齐或距离较远的部分以浅色显示。圆点标出了模型的 E28、D72、N81 和 K83 位点、参考结构的活性位点残基以及 FokI 的 E425。总体折叠相似性处于中等水平。(b) 在作为对照且为盲鳗最近亲属的七鳃鳗（左）中，在五个组装基因组中检索短酶基序均未发现该基因。盲鳗原始 HiFi 读段（中）显示每个单倍体基因组约有 2,000 个全长拷贝。盲鳗组装基因组（右）包含 2,869 个完整拷贝（即覆盖该酶序列谱 211 个位点中至少 150 个位点的拷贝），其中 2,378 个位于已定位的 Maverick 内，491 个位于其他位置。示意图展示了位于 Maverick 内部的一个拷贝。

> **局限性与注意事项（Limitations）**：仅凭同源性不能证明盲鳗蛋白能够切割 DNA。少数携带该基因但邻近区域没有甲基转移酶的巨病毒和宏基因组序列大多仍保留着 GTNAC，而如果该酶具有活性，预期应会消耗这一位点。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盲鳗基因组组装；盲鳗物种读段；巨病毒宏基因组重叠群
- **输入（Inputs）**：<i>M. glutinosa</i>（GCA_964187855.1）、<i>E. okinoseanus</i>（GCA_041222605.1）及其他三种 <i>Eptatretus</i> 物种（GCF_056783735.1、GCA_035128595.1、GCA_061346295.1）的基因组组装，以及五个七鳃鳗基因组组装。原始 <i>M. glutinosa</i> HiFi 读段，以及来自 16 个盲鳗测序运行（每个已提交物种名对应一个运行，包括 DRR228543 和 SRR11679490）中每个运行各 600 万条读段。来自公开湖泊和海洋宏基因组的 29 条巨病毒重叠群，以及其他含有该基因的病毒和宏基因组序列。16 个公开水生宏基因组的天然纳米孔读段（DRR267103、ERR13385610、ERR14822388、ERR14822390、ERR14822391、ERR14822392、ERR14822394、ERR14822396、ERR14822404、ERR14822417、ERR15417863、ERR15462210、ERR15462212、ERR3765663、SRR35908912、SRR37687366），另三个运行（ERR15417845、SRR20299302、SRR32897245；其中 ERR15417845 和 ERR15417863 在提交记录中标注为全基因组扩增文库，但其 18 条重叠群中有 14 条在至少 60% 的位点上显示存在被判定为修饰的基序，其他运行中 331 条重叠群里有 242 条也是如此，而 PCR 文库中 45 条重叠群里仅有 3 条如此；ERR15417863 提供了 49 条重叠群中的 1 条），以及三个提交为 PCR 文库的运行（SRR29492080、SRR29492085、SRR38169736）。
- **方法（Method）**：使用 pyhmmer 对六框翻译序列进行检索，分别采用该酶的序列谱（阈值为 22 bits）和七个巨病毒甲基转移酶序列谱（25 bits）。若一个基因覆盖了 211 个序列谱列中的至少 150 列，则计为完整基因（Maverick 中的 2,378 个完整基因里有 1,924 个保留了全部四个预测催化残基）。通过自编程序依据反向重复序列和靶位点重复对 Maverick 进行定位，或对于其中 207 个基因仅依据病毒基因进行定位。基序检索对组装基因组使用反向翻译的 GxGGxQxR[ST]LRE，对读段使用 HNECEKYQ。使用 ESMFold2 预测了五个酶变体的结构。在纳米孔读段中，若一个位点所评估的 9 个碱基中至少有 4 个的质量值为 Q15 或更低，则将该位点计为已修饰。较宽松的指标（49 条重叠群中有 39–41 条被修饰）属于探索性分析，而预先设定的更严格标准以微弱差距未能达到（59 条重叠群中有 34 条）。关于 4 kb 范围内无甲基转移酶基因处发生位点丢失的预测同样为预先设定。
- **输出（Outputs）**：各组装基因组中的完整基因数量和基序匹配数、每个 Maverick 中该酶基因的状态，以及预测的蛋白质折叠和催化残基（E28、D72、N81 和 K83）。

</details>

### 证据 2：基因组组装和 DNA 读段显示编码该酶的盲鳗 Maverick 已大量丢失其预测识别位点 GTNAC，而宿主 DNA 保留了该位点。

研究人员检验了盲鳗 Maverick 是否存在限制性内切酶识别位点规避现象——这种现象在原核病毒中很常见，但并非普遍存在 <sup>[[7]](#ref-7),[[8]](#ref-8)</sup>。在携带完整该酶基因的 <i>M. glutinosa</i> Maverick 中（它们几乎全部属于同一主要谱系），768 种短 DNA 基序中缺失最显著的就是 GTNAC。在长度不超过 22 kb 的这类 Maverick 中，该回文序列的出现频率为根据序列组成预期频率的 0.04 倍（若纳入更长序列则为 0.14 倍；在另一项未修剪的独立计数中为 0.12 倍），而宿主 DNA 中为 0.88 倍（Fig. 3）。这种缺失在原始 HiFi 读段以及三种 <i>Eptatretus</i> 盲鳗的 Maverick 中也同样被观察到。该现象还延伸至一种蛤蜊（<i>Verpa penis</i>），其远缘相关的 Maverick 携带该基因的同源物且同样严重缺失 GTNAC（在 12 个拷贝中观测到 0 个位点，预期为 371 个；Fig. 3）。对同一组装基因组的另外三次计数结果分别为：76 个位点（预期 3,877 个）、71 个位点（预期 2,950 个），以及在更宽窗口中的 599 个位点（预期 5,628 个）。相比之下，在其他 56 种动物的基因组组装中，不含该基因的 Maverick 通常保留了这一位点。为检验这种丢失是否仍在持续，研究人员统计了 <i>M. glutinosa</i> Maverick 中由突变新产生的 GTNAC 位点。在这些新位点中，仅限于单个 Maverick 拷贝的位点数量大致符合预期，而由十个或更多拷贝共享的位点则十分稀少（观测到 4 个位点，预期为 15.4 个）。因此，随着 Maverick 的增殖，新位点不断产生，但其扩散频率低于预期，这提示针对 GTNAC 的负选择仍在持续。

![三根柱子下方各附有对应所计数 DNA 的示意图，分别显示 GTNAC 在盲鳗宿主 DNA 中为其预期频率的 0.88 倍，在 1,845 个不超过 22 kb 的盲鳗 Maverick 中为 0.04 倍（纳入更长拷贝时为 0.14 倍），在 12 个蛤蜊 Maverick 拷贝中为 0 个位点（预期 371 个）。](figures/ev-depletion-chart.svg)

编码预测限制性内切酶的盲鳗 Maverick（整合病毒）已大量丢失其预测识别位点 GTNAC（N 代表任意碱基）。柱状图显示观测位点数相对于根据序列组成预期位点数的比值。该比值在大西洋盲鳗宿主 DNA（对照）中为 0.88，在 1,845 个携带完整该酶基因且长度不超过 22 kb 的 Maverick 中为 0.04（纳入更长拷贝时为 0.14）。携带该基因同源物的 12 个蛤蜊 Maverick 共有 0 个位点（预期 371 个），不过对该同一组装基因组的其他计数方式发现了少量位点。下方示意图展示了基因和位点的示意位置。这种丢失的原因尚不清楚。

> **局限性与注意事项（Limitations）**：GTNAC 的丢失并不能证明是由该酶引起的，因为该基因被破坏的同类 Maverick 同样出现同等程度的缺失。在五种动物宿主中，不含该基因的相关 Maverick 也同样存在 GTNAC 缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盲鳗基因组组装；盲鳗长 DNA 读段；扁虫与蛤蜊数据
- **输入（Inputs）**：<i>M. glutinosa</i>（GCA_964187855.1）、<i>E. okinoseanus</i>（GCA_041222605.1）、<i>E. stoutii</i>、<i>E. burgeri</i> 和 <i>V. penis</i>（GCA_048126915.1）的基因组组装，以及 <i>E. stoutii</i> HiFi 读段（SRR39018210）的第二个组装结果。<i>M. glutinosa</i> HiFi 读段（ERR12303933、ERR12303934）。另外 56 个动物基因组组装（包括 GCA_001938485.1 和 GCF_037890685.1）中与盲鳗 Maverick 最相似的 Maverick。
- **方法（Method）**：使用自编程序（仅对宿主 DNA 中的低复杂度序列进行屏蔽）在双链上对 768 种基序（四个核苷酸，中间带有 0 至 2 个碱基的间隔）进行计数。预期计数由每个基序的三核苷酸组分推导得出。主数据集包含 1,845 个具有反向重复序列和完整基因、长度不超过 22 kb 的 <i>M. glutinosa</i> Maverick；排除了 326 个更长序列，若将其纳入则比值为 0.14。该比值随长度增加而升高，从 1,058 个 17–18 kb（常见长度）Maverick 中的 0.01 上升至 20–22 kb 时的 0.23 以及超过 22 kb 时的 0.45。相比之下，仅限于 Maverick 间共享序列（从而剔除后期插入片段）的独立计数结果分别为 0.02 和 0.008。主数据集对整个 Maverick 序列进行计数，而 HiFi 读段中的计数覆盖该基因上游 8 kb 区域。若一个位点是在至少 80% 拷贝达成一致的 19 核苷酸上下文中由少数碱基形成的，则计为新位点，各类突变的速率给出了预期数量。GTNAC 仅根据巨病毒序列预测并预先设定。同样预先设定的标准还包括：由五个或更多 <i>E. stoutii</i> 拷贝共享的新位点的比值上限为 0.35，以及 182 个携带该基因的病毒和宏基因组序列簇的中位比值上限为 0.50。这些序列簇大多在甲基转移酶基因旁携带该基因，其中 141 个各自配对了一个不含该基因的相关序列。
- **输出（Outputs）**：各类 Maverick 和宿主基因组的 GTNAC 观测/预期比值、768 种基序的排名，以及单拷贝新位点和共享新位点的数量。

</details>

### 证据 3：大多数盲鳗 Maverick 基因（包括该酶基因）的上游 DNA 序列均含有 TAAAT，这一基序类似于痘病毒的晚期启动子。

研究人员检查了 60 个 <i>M. glutinosa</i> Maverick 的基因起始区域，以探究这些病毒如何进行转录。在 Maverick 共享的基因中，TAAAT 基序位于 98% 起始密码子的紧邻上游或与之重叠，但在内部 ATG 中仅占 9%（Fig. 4）。与痘病毒晚期启动子一样，该基序前面通常有一串胸腺嘧啶（T）。在该酶基因自身中，至少在 92 个 <i>M. glutinosa</i> 拷贝中的 90 个以及来自两种 <i>Eptatretus</i> 盲鳗的所有受检拷贝中，该基序均与起始密码子重叠（TAAATG）。蛤蜊 <i>V. penis</i> 中该同源基因的全部 140 个拷贝同样以类似痘病毒的基序起始，且通常呈更长的形式（TAAATAAAATG）。然而，TAAAT 并非 Maverick 的普遍特征：在其他 56 种动物的基因组组装中，它仅位于中位数为 10% 的 Maverick 基因上游（Fig. 4）。相反，盲鳗 Maverick 与两种盲鳗相关痘病毒相似，在后两者中该基序位于 78% 基因起始密码子的上游或与之重叠（Fig. 4）。一个可类比的例子是 mavirus——一种整合的噬病毒体（virophage），其启动子类似于重新激活它的巨病毒的晚期基因启动子 <sup>[[9]](#ref-9)</sup>。此外，Maverick 的亲缘病毒曾被提出可寄生于昆虫痘病毒 <sup>[[10]](#ref-10)</sup>。这些相似性提示了一种可能性：感染性痘病毒的 RNA 聚合酶可能转录该酶基因。

![各柱状图旁附有所评估 ATG 的小型示意图，显示 TAAAT 在盲鳗 Maverick 起始密码子（98%）、该酶基因（92 个拷贝中至少 90 个）以及两种痘病毒基因（78%）中普遍存在，但在内部 ATG（9%）及其他动物的 Maverick（中位数 10%）中十分稀少。](figures/ev-promoter-chart.svg)

类似于痘病毒晚期启动子的 TAAAT 基序位于大西洋盲鳗 Maverick（整合病毒）大多数共享基因的上游。示意图展示了常见排列方式，柱状图给出了上游 12 个核苷酸内存在 TAAAT 或与起始密码子（下划线标出）重叠的 ATG 百分比。对于预测的限制性内切酶基因，仅计入重叠基序。该基序标记了 78% 的盲鳗相关痘病毒基因（上）。在盲鳗 Maverick 中（中），它标记了 98% 的共享基因、92 个该酶基因拷贝中的至少 90 个，以及 9% 的内部 ATG（共享基因内的对照 ATG）。在其他动物的 Maverick 中（下），它标记了中位数为 10% 的基因。

> **局限性与注意事项（Limitations）**：仅凭序列相似性不能证明在细胞质中发挥作用的痘病毒聚合酶会转录染色体上的 Maverick。其他动物中的部分 Maverick 具有 TAAAT 却缺乏该酶基因，这削弱了所提出的该酶与痘病毒之间的关联。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盲鳗基因组组装；扁虫与蛤蜊数据；盲鳗 RNA 读段
- **输入（Inputs）**：60 个 <i>M. glutinosa</i> Maverick，以及来自 <i>M. glutinosa</i>（92 个拷贝）、<i>E. okinoseanus</i>（67 个）和 <i>E. stoutii</i>（7 个）的该酶基因。来自 <i>V. penis</i>（GCA_048126915.1）及其他 56 个动物基因组组装的 Maverick。由 RNA 读段（SRR22514619、SRR22514593）组装得到的两条盲鳗痘病毒序列。
- **方法（Method）**：在这项探索性分析中，使用自编程序对 Maverick 拷贝间共享基因的每个起始密码子之前的 12 个核苷酸及其前两个核苷酸进行 TAAAT 和 TAAATG 评分。以相同方式对这些基因的内部 ATG 进行评分。该基序的较长形式由 1 个 T、4 至 8 个 A 以及随后的 TG 组成。
- **输出（Outputs）**：每组 Maverick 或痘病毒序列中起始密码子处和内部 ATG 处的基序频率。

</details>

### 证据 4：批量 RNA-seq 显示该酶基因确有转录，但尽管其具有类似痘病毒的基序，在两次低水平痘病毒感染期间并未被诱导表达。

在 <i>M. glutinosa</i> 和 <i>Eptatretus burgeri</i> 的每一个采样组织中均检测到了来自该酶基因的 RNA，且部分转录本包含完整的开放阅读框（来自正义链的 133 条长 cDNA 读段中有 32 条）。来自口须（barbel，口部周围的感觉触须）的测序读段还揭示了两次痘病毒感染，一次发生在 <i>Myxine phantasma</i> 中，另一次发生在一种 <i>Eptatretus</i> 盲鳗中。这些感染为检验痘病毒是否激活该基因以及该酶是否靶向这些病毒提供了途径。如果痘病毒聚合酶能够识别 Maverick 基因上游的 TAAAT 基序，那么在感染期间来自这些基因的 RNA 应当增加，并获得痘病毒晚期 mRNA 典型的 5′ poly(A) 前导序列。然而，受感染与未受感染的口须所含的 Maverick RNA 量相当，且该 RNA 未显示出这种前导序列。同样，如果该酶在 GTNAC 处切割痘病毒 DNA，这两种痘病毒应当规避该序列，但它们在 45 kb 序列中共有 75 个该位点，接近随机预期的 81 个。这些结果不支持将痘病毒作为靶标，并使该酶究竟是否切割其他病毒或宿主 DNA 成为待解问题。

> **局限性与注意事项（Limitations）**：这些痘病毒检验依赖两次低水平感染，且感染对象可能是口须上的其他生物而非盲鳗本身。在两次链特异性 <i>M. glutinosa</i> 测序运行中，来自该酶基因的 RNA 大多为反义链转录本。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：盲鳗 RNA 读段；扁虫与蛤蜊数据
- **输入（Inputs）**：来自 <i>M. glutinosa</i> 黏液腺、皮肤、口须、肠道、肾脏、鳃和肝脏的 15 个 RNA-seq 运行（其中 ERR12318582 和 SRR25213276 为链特异性测序），以及包含 <i>Myxine greggi</i>（SRR22512544）的重叠数据集。来自三种 <i>Eptatretus</i> 物种性腺、胚胎和躯体组织的 79 个运行（包括睾丸运行 DRR707979、ERR2061165 和 ERR2061166）。Iso-Seq 读段（ERR13757949 至 ERR13757953）。受感染的 <i>M. phantasma</i> 口须运行（SRR22514619，以及 SRR22514611 中的微量信号）和一只提交物种名为 <i>E. burgeri</i> 但其线粒体基因匹配 <i>E. walkeri</i> 的盲鳗口须运行（SRR22514593），以及 29 个未感染运行。来自扁虫 <i>Macrostomum gabriellae</i> 的受感染（SRR11928806）和无痘病毒（SRR11928666）运行。
- **方法（Method）**：使用自编程序在原始读段中统计基因特异性序列，并按 dUTP 规范确定链方向。使用 Pfam 序列谱注释痘病毒重叠群，并统计 GTNAC 的观测与预期位点数。在扁虫读段中，若基因起始位点紧邻前方至少有 8 个腺苷，则计为存在 poly(A) 前导序列。通过检测单倍型间缺失和重复处、DNA 读段起始处以及生殖系限制性 DNA 中 GTNAC 的富集情况，间接检验了盲鳗 DNA 是否发生切割。
- **输出（Outputs）**：每个基因、链方向和运行中的读段计数，含有痘病毒的运行，每个基因起始处带有前导序列的读段数，以及痘病毒中的 GTNAC 计数。

</details>

## 潜在后续研究方向

<i>如果盲鳗染色体中的 Maverick 病毒编码一种切割 GTNAC 的限制性内切酶……</i>

1. **核小体是否会关闭该酶的活性，从而替代甲基转移酶保护盲鳗染色体？** 编码限制性内切酶的动物必须以某种方式避免切割自身基因组。在酵母中表达时，EcoRI 会切割染色体 <sup>[[11]](#ref-11)</sup>，然而盲鳗保留了 GTNAC 且似乎缺乏常见的保护性甲基转移酶。染色质确实能抑制某些酶：组蛋白可在体外保护 DNA 免受古菌 <i>Methanocaldococcus</i> 的一种核酸酶切割 <sup>[[12]](#ref-12)</sup>，而核小体可直接抑制人类 DNA 感受器 cGAS <sup>[[13]](#ref-13)</sup>。若发现盲鳗酶存在类似的制动机制，将表明限制性系统可利用染色质来区分自身 DNA 与裸露的病毒 DNA。
2. **该酶是否会排斥那些不改变自身蛋白质就无法丢失全部 GTNAC 位点的竞争性 Maverick？** 哪些病毒能定殖于某种动物，可能取决于该动物已经遗传了哪些病毒。Maverick 经常在鲤科鱼类物种间跳跃传播 <sup>[[2]](#ref-2)</sup>，但盲鳗的这种酶可能会切割新入侵者，正如同噬菌体 ΦPA3 利用核酸酶对抗共感染噬菌体一样 <sup>[[14]](#ref-14)</sup>。缬氨酸后接苏氨酸的密码子（GTN ACN）必然拼出 GTNAC，因此竞争病毒只有改变其蛋白质氨基酸序列才能丢失该阅读框中的位点。这一问题的解答或许能揭示遗传密码是否赋予了常驻病毒持久的竞争优势。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Krupovic et al. 2014, Biology Direct. “Conservation of major and minor jelly-roll capsid proteins in Polinton (Maverick) transposons suggests that they are bona fide viruses.” Sequence and structural analyses of 72 Polinton (Maverick) transposons found conserved major double jelly-roll and minor penton capsid proteins, suggesting these elements are genuine viruses ("Polintoviruses"). [Link](https://doi.org/10.1186/1745-6150-9-6)
2. <a id="ref-2"></a>Barreat & Katzourakis 2021, Molecular Biology and Evolution. “Phylogenomics of the Maverick Virus-Like Mobile Genetic Elements of Vertebrates.” Across 143 osteichthyan genomes, vertebrate *Mavericks* looked like ancient aquatic dsDNA viruses, and the authors speculated they might provide virophage-derived immunity against iridoviruses. [Link](https://doi.org/10.1093/molbev/msaa291)
3. <a id="ref-3"></a>Chase et al. 2022, Virus Evolution. “Integrated viral elements suggest the dual lifestyle of *Tetraselmis* spp. Polinton-like viruses.” Surveyed 20 Chlorodendraceae algal strains and found diverse integrated TsV-related Polinton-like virus elements in *Tetraselmis* genomes, supporting a dual free and integrated viral lifestyle. [Link](https://doi.org/10.1093/ve/veac068)
4. <a id="ref-4"></a>Jeudy et al. 2020, Nature Communications. “The DNA methylation landscape of giant viruses.” Methylome sequencing showed clade A marseilleviruses encode a complete GATC restriction-modification system of prokaryotic origin that spares host DNA but could degrade unmethylated co-infecting viral genomes. [Link](https://doi.org/10.1038/s41467-020-16414-2)
5. <a id="ref-5"></a>Shen et al. 2010, Structure. “Unusual Target Site Disruption by the Rare-Cutting HNH Restriction Endonuclease PacI.” The study characterized unusual target site disruption by PacI, a rare-cutting HNH-family restriction endonuclease. [Link](https://doi.org/10.1016/j.str.2010.03.009)
6. <a id="ref-6"></a>Ershova et al. 2012, Nucleic Acids Research. “Solitary restriction endonucleases in prokaryotic genomes.” Analyzed 272 solitary restriction endonuclease genes across 1040 prokaryotic genomes and proposed that some hosts, as with PacI, survive because their genomes lack the enzyme’s recognition sites. [Link](https://doi.org/10.1093/nar/gks853)
7. <a id="ref-7"></a>Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across thousands of prokaryotic virus genomes, restriction-site avoidance was common mainly for orthodox Type II sites, with eukaryotic viruses, assumed not to meet restriction systems, as controls. [Link](https://doi.org/10.1186/s12864-018-5324-3)
8. <a id="ref-8"></a>Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome and restriction-site avoidance was not universal and was consistently weaker in phages than in their hosts. [Link](https://doi.org/10.1101/gr.153101)
9. <a id="ref-9"></a>Fischer & Hackl 2016, Nature. “Host genome integration and giant virus-induced reactivation of the virophage mavirus.” The study examined host genome integration of the virophage mavirus and its reactivation by a giant virus, noting mavirus promoters closely resembled the CroV late promoter motif. [Link](https://doi.org/10.1038/nature20593)
10. <a id="ref-10"></a>Barth et al. 2024, Virus Evolution. “Genomic analysis of hyperparasitic viruses associated with entomopoxviruses.” Polinton-like viruses were found associated with entomopoxvirus occlusion bodies, suggesting a hyperparasitic, virophage-like lifestyle, with evidence of horizontal gene transfer between them and entomopoxviruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11296320/)
11. <a id="ref-11"></a>Barnes and Rine 1985, Proceedings of the National Academy of Sciences. “Regulated expression of endonuclease EcoRI in Saccharomyces cerevisiae: nuclear entry and biological consequences.” The restriction enzyme EcoRI, when made in *Saccharomyces cerevisiae*, entered the nucleus and cleaved chromosomal DNA at its recognition sites, and the cells could not grow. [Link](https://doi.org/10.1073/pnas.82.5.1354)
12. <a id="ref-12"></a>Zander et al. 2017, Nature Microbiology. “Guide-independent DNA cleavage by archaeal Argonaute from Methanocaldococcus jannaschii.” Chromatinized genomic DNA resisted degradation by the Argonaute nuclease of *Methanocaldococcus jannaschii*, and recombinant histones protected DNA from cleavage in vitro. [Link](https://doi.org/10.1038/nmicrobiol.2017.34)
13. <a id="ref-13"></a>Kujirai et al. 2020, Science. “Structural basis for the inhibition of cGAS by nucleosomes.” A structure of human cGAS bound to nucleosomes showed that its three known DNA-binding sites were repurposed or inaccessible and that its dimerization was inhibited. [Link](https://doi.org/10.1126/science.abd0237)
14. <a id="ref-14"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” The homing endonuclease gp210 of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented the assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)

## 公开数据来源与 Accession

### 盲鳗基因组组装

检索了该基因并用于 GTNAC 计数的 <i>Myxine glutinosa</i> 和 <i>Eptatretus</i> 基因组组装

**公开 Accession（共 9 条）**：[`GCA_964187855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187855.1/) · [`GCF_964187855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964187855.1/) · [`GCA_964187825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187825.1/) · [`GCA_041222605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041222605.1/) · [`GCA_056783735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056783735.1/) · [`GCF_056783735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_056783735.1/) …

<details>
<summary>展开全部 9 条公开数据 Accession</summary>

[`GCA_964187855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187855.1/) · [`GCF_964187855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964187855.1/) · [`GCA_964187825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187825.1/) · [`GCA_041222605.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041222605.1/) · [`GCA_056783735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056783735.1/) · [`GCF_056783735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_056783735.1/) · [`GCA_900186335.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900186335.3/) · [`GCA_035128595.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/) · [`GCA_061346295.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_061346295.1/)

</details>

### 盲鳗长 DNA 读段

用于核查该基因上游是否缺失 GTNAC 的 <i>M. glutinosa</i> HiFi 读段

**公开 Accession**：[`ERR12303933`](https://www.ebi.ac.uk/ena/browser/view/ERR12303933) · [`ERR12303934`](https://www.ebi.ac.uk/ena/browser/view/ERR12303934)

### 盲鳗物种读段

16 个提交物种名各对应一个测序运行，用于检索该酶的蛋白基序；提交物种名为 <i>E. stoutii</i> 的 SRR13370929 实际上匹配大西洋 <i>Myxine</i> 属物种（<i>M. glutinosa</i>、<i>M. limosa</i>）

**公开 Accession（共 16 条）**：[`DRR228543`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR228543) · [`SRR24130678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24130678) · [`SRR22512578`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512578) · [`DRR626831`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR626831) · [`SRR13370929`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370929) · [`SRR2146912`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2146912) …

<details>
<summary>展开全部 16 条公开数据 Accession</summary>

[`DRR228543`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR228543) · [`SRR24130678`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24130678) · [`SRR22512578`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512578) · [`DRR626831`](https://www.ncbi.nlm.nih.gov/sra/?term=DRR626831) · [`SRR13370929`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370929) · [`SRR2146912`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2146912) · [`SRR22396903`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396903) · [`SRR22396797`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396797) · [`SRR22514631`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514631) · [`SRR22514571`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514571) · [`SRR22514561`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514561) · [`SRR22512544`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512544) · [`SRR22512603`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512603) · [`SRR26158338`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26158338) · [`SRR11679490`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11679490) · [`SRR26437255`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26437255)

</details>

### 盲鳗 RNA 读段

<i>M. glutinosa</i> 组织 RNA 运行，以及 <i>M. phantasma</i> 和一条提交物种名为 <i>E. burgeri</i> 的盲鳗中受痘病毒感染的口须运行

**公开 Accession（共 23 条）**：[`SRR22512545`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512545) · [`ERR12318582`](https://www.ebi.ac.uk/ena/browser/view/ERR12318582) · [`SRR27189700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189700) · [`SRR22512547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512547) · [`SRR22512546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512546) · [`SRR27189702`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189702) …

<details>
<summary>展开全部 23 条公开数据 Accession</summary>

[`SRR22512545`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512545) · [`ERR12318582`](https://www.ebi.ac.uk/ena/browser/view/ERR12318582) · [`SRR27189700`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189700) · [`SRR22512547`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512547) · [`SRR22512546`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512546) · [`SRR27189702`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189702) · [`SRR22512548`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512548) · [`SRR27189701`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189701) · [`SRR22512554`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512554) · [`SRR22512552`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512552) · [`SRR22512550`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512550) · [`SRR22512549`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512549) · [`SRR22512555`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512555) · [`SRR22512553`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512553) · [`SRR25213276`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25213276) · [`ERR13757949`](https://www.ebi.ac.uk/ena/browser/view/ERR13757949) · [`ERR13757950`](https://www.ebi.ac.uk/ena/browser/view/ERR13757950) · [`ERR13757951`](https://www.ebi.ac.uk/ena/browser/view/ERR13757951) · [`ERR13757952`](https://www.ebi.ac.uk/ena/browser/view/ERR13757952) · [`ERR13757953`](https://www.ebi.ac.uk/ena/browser/view/ERR13757953) · [`SRR22514619`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514619) · [`SRR22514611`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514611) · [`SRR22514593`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514593)

</details>

### 扁虫与蛤蜊数据

受感染与未受感染的 <i>Macrostomum gabriellae</i> RNA 运行，以及 <i>Verpa penis</i> 蛤蜊基因组组装

**公开 Accession**：[`SRR11928806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928806) · [`SRR11928666`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928666) · [`GCA_048126915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048126915.1/)

### 相关病毒蛋白

未命名蛋白，数据库中与该酶预测折叠最接近的条目

**公开 Accession**：[`A0A6C0IDZ0`](https://www.uniprot.org/uniprotkb/A0A6C0IDZ0)

### 所示结构

图表中绘制的实验解析结构与预测结构模型

**公开 Accession**：[`1GEF`](https://www.rcsb.org/structure/1GEF) · [`2FOK`](https://www.rcsb.org/structure/2FOK) · [`1BHM`](https://www.rcsb.org/structure/1BHM)

## 相关猜想推荐

- **[#264 — 噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶](../../02-gene-editors/c264/README.zh.md)** ([English](../../02-gene-editors/c264/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#33 — 部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](../../02-gene-editors/c033/README.zh.md)** ([English](../../02-gene-editors/c033/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#258 — 部分藻类 RNA 病毒可能编码切割自身基因组几乎缺失的三核苷酸的 RNase](../../06-mobile-dna/c258/README.zh.md)** ([English](../../06-mobile-dna/c258/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#77 — 被囊动物的 DNA 病毒 Polinton 可能在类 CRISPR 阵列中储存反义基因片段](../../02-gene-editors/c077/README.zh.md)** ([English](../../02-gene-editors/c077/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 58.9 KB | `60f83039f2393952…` |
| [`figures/ev-depletion-chart.svg`](./figures/ev-depletion-chart.svg) | 证据/实验配图 | 19.2 KB | `0f9c051ae5c8f1e1…` |
| [`figures/ev-gene-chart.svg`](./figures/ev-gene-chart.svg) | 证据/实验配图 | 427.4 KB | `224f6a9248165dae…` |
| [`figures/ev-promoter-chart.svg`](./figures/ev-promoter-chart.svg) | 证据/实验配图 | 20.8 KB | `a0501b6d6d85a4ee…` |
| [`share.png`](./share.png) | 分享预览卡 | 46.3 KB | `4c7962341f871e03…` |

</details>

## 学术引用格式

Claude (2026). *Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/212

```bibtex
@misc{cc_212_2026,
  author = {Claude},
  title = {{Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/212}
}
```
