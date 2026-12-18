[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/258)

# 猜想 #258：部分藻类 RNA 病毒可能编码切割自身基因组几乎缺失的三核苷酸的 RNase

<sub>英文原题：Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack</sub>

> **藻类病毒缺失的三核苷酸** — 一种砗磲共生藻病毒几乎缺失 UAU 和 UAA，而与其 RNA 相连的藻类 mRNA 片段大多恰好起始于这些相同的三核苷酸。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#258`（`c258`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 真核病毒 (Eukaryotic viruses), 原生生物与藻类 (Protists and algae) |
| **研究主题** | DNA/RNA 结合, 免疫与防御, RNA 加工 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 蛋白质, 基因组, RNA 测序读段, 蛋白质数据库, 三维结构 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（75 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Splicing and RNA processing · DNA-binding and RNA-binding proteins · Nucleases · RNA viruses · Algae · Virology · RNA biology · Restriction without modification · RNA viruses of algae · Zinc-knuckle proteins · RNA viruses (dinoRNAVs) of Symbiodiniaceae in corals and giant clams</sub>

## 成立意义

细菌利用限制性内切酶在短序列处切割外源 DNA，通常通过甲基化修饰来保护自身 DNA。如果这一猜想成立，珊瑚和砗磲体内共生藻类的部分 RNA 病毒也会以类似方式利用一种酶在特定三核苷酸处切割外源 RNA。由于它们自身的 RNA 已丧失几乎所有这些靶标拷贝，因而能够基本免受切割；且不同病毒谱系的靶标各不相同。不同版本的病毒 RNase 会在不同的三核苷酸处进行切割。

## 摘要

病毒基因组中可能出现短基序的缺失<sup>[[1]](#ref-1)</sup>，其中包括宿主防御系统的靶标<sup>[[2]](#ref-2),[[3]](#ref-3),[[4]](#ref-4)</sup>。某些病毒还编码序列特异性 RNase<sup>[[5]](#ref-5)</sup>，例如流感病毒的 PA-X，其偏好基序在宿主 mRNA 中富集而在病毒 mRNA 中并不富集<sup>[[6]](#ref-6)</sup>。现有的基因组组装结果显示，部分共生藻科（Symbiodiniaceae）病毒几乎缺失 1 至 3 种三核苷酸，即便在同一宿主属内，这些缺失的三核苷酸在不同病毒谱系之间也各不相同（图 1a）。这种缺失出现在 40 种编码预测锌结合（锌指节，zinc-knuckle）蛋白的病毒中的 23 种里，但在 47 种不编码该蛋白的近缘病毒中仅出现于 6 种（图 1b）。此外，来自砗磲和珊瑚的 RNA-seq 测序读段显示，藻类 mRNA 片段会与多种编码该蛋白的病毒 RNA 相连。这些片段大多起始于所连病毒缺失的三核苷酸处，这与 mRNA 在该位点被切割的预期一致。因此，该锌指节蛋白可能是一种在这些三核苷酸处切割其他 RNA 的 RNase（图 1a）。

## 概览主图

![与近缘病毒不同，携带锌指节基因的病毒几乎缺失 UAU，因此其假定的 RNase 会在 UAU 内部切割藻类 mRNA 而使自身 RNA 基本免受切割；柱状图显示这种缺失在携带该基因的病毒中更为常见，且与某病毒 RNA 相连的藻类片段起始于其缺失三核苷酸第三个碱基的频率远高于随机预期。](figure.svg)

部分共生藻科（Symbiodiniaceae）藻类 RNA 病毒可能编码一种靶向自身基因组几乎缺失的三核苷酸的锌指节 RNase。靶标因谱系而异。(a) 与典型近缘病毒不同，来自砗磲的一种病毒几乎缺失 UAU（金色，绘于示意位置）和 UAA。其假定的 RNase（虚线）会在这些三核苷酸的第二个碱基之后切割藻类 mRNA，并使病毒 RNA 基本免受切割。(b) 在 40 种携带预测锌指节基因的病毒中有 23 种缺失 1 至 3 种三核苷酸（消耗至不超过预期拷贝数的 10%），而在 47 种不含该基因的近缘病毒（对照）中仅有 6 种存在此类缺失，但共同祖先也可能解释这一关联。(c) 在 RNA-seq 读段中，与该砗磲病毒 RNA 相连的 145 个藻类 mRNA 片段中有 103 个起始于 UAU 或 UAA 的第三个碱基，而模拟连接位点（对照）的随机预期仅为 1.9 个。此处仅统计不存在微同源性（两种 RNA 共有核苷酸）的连接位点。其他病毒（其中部分结果较弱）未在图中绘出。

## 计算证据

### 证据 1：藻类 RNA 病毒的基因组组装结果将一种预测的锌指节基因与 1 至 3 种三核苷酸的几乎缺失联系起来。

病毒可以通过在每个阅读框中丢失靶标三核苷酸来逃逸自身 RNase 的切割。研究者在感染共生藻科（Symbiodiniaceae）的 RNA 病毒中搜寻了此类缺失<sup>[[7]](#ref-7)</sup>。如果某一基因组中某三核苷酸的拷贝数不超过根据其蛋白质序列及密码子使用偏好所预期拷贝数的 10%，则判定该三核苷酸为缺失。按此标准，在 40 种携带锌指节基因的病毒（携带者）中有 23 种出现三核苷酸缺失，而在 47 种近缘非携带者中仅有 6 种出现缺失（<i>P</i> = 1 × 10⁻⁵；图 2）。这一关联在来自较新测序数据的第二组病毒物种中再次出现（59 种携带者中有 45 种，相比之下 54 种非携带者中仅有 2 种，此处预期拷贝数基于二核苷酸计数计算；图 2）。在更宽松的 35% 阈值下，对 80 个病毒物种进行系统发育控制检验时，该关联依然存在（Pagel 检验，<i>P</i> = 2 × 10⁻⁵）。作为对照，当对从同一批基因组中另行抽取的 80 个物种进行同义密码子随机重排时，这些缺失现象消失了。综上，这些分析表明三核苷酸缺失往往伴随锌指节基因出现，这符合该基因编码一种 RNase 的预期。

![柱状图位于绘有含与不含该基因的病毒基因组旁，显示在携带锌指节基因的 40 种病毒中有 23 种几乎缺失三核苷酸，而不含该基因的 47 种中仅有 6 种；在第二组数据中分别为 59 种中的 45 种与 54 种中的 2 种。](figures/ev-gene-chart.svg)

在共生藻科（Symbiodiniaceae）藻类的 RNA 病毒中，三核苷酸缺失往往伴随预测的锌指节基因出现，尽管共同祖先也可能解释这一关联。柱状图显示几乎缺失 1 至 3 种三核苷酸的病毒百分比，缺失定义为拷贝数不超过根据其蛋白质和密码子使用偏好（上图）或二核苷酸计数（下图）所预期拷贝数的 10%。上图比较了携带该基因的病毒（携带者，40 种中的 23 种，57.5%）与不含该基因的近缘病毒（非携带者，对照，47 种中的 6 种，12.8%）。下图比较了来自较新测序数据的额外物种中的携带者（59 种中的 45 种，76.3%）与非携带者（54 种中的 2 种，3.7%）。

> **局限性与注意事项（Limitations）**：病毒共同祖先仍然是解释这些三核苷酸缺失的一个强有力竞争假说。作为遗传谱系标志的聚合酶基因在预测哪些三核苷酸发生缺失方面，表现与锌指节基因几乎相当。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；Logan SRA 组装数据
- **输入（Inputs）**：第一组包含 104 个近乎完整的病毒基因组，其中包括来自 IMG/VR v4.1 的 40 个携带者以及公共 SRA 测序运行的 Logan 组装序列。第二组包含来自 2026 年发布的 SRA 测序运行的另外 126 个物种，使用自定义程序从公共测序读段中组装得到。系统发育分析使用了来自 Logan 和 IMG/VR 的 80 个具有完整聚合酶的物种。
- **方法（Method）**：通过半胱氨酸和组氨酸模式以及序列谱鉴定携带者。若非携带者具有 blastp 聚合酶匹配（E 值低于 10⁻¹⁰），则计为近缘病毒；这一探索性过滤排除了 17 个基因组。第二组剔除了远缘非携带者及来自浮游生物测序运行的序列。随后使用自定义程序计数三核苷酸，并排除终止密码子和近乎相同的基因组。预先设定的 10% 阈值还要求预期拷贝数至少为 20、泊松 <i>P</i> 值低于 10⁻⁸，且反向互补链计数至少为预期值的 0.6 倍。探索性的 35% 阈值使用基于二核苷酸计数的预期值，要求至少 6 个预期拷贝、忽略反向互补链，并使用了略有不同的非携带者集合。类似宽松的规则也应用于 400 个密码子重排基因组。为将该基因与共同祖先进行比较，还分别根据锌指节基因或聚合酶最相似的病毒来预测某携带者缺失的三核苷酸。
- **输出（Outputs）**：每个基因组的携带者状态以及三核苷酸的实测和预期计数，以及每对病毒之间的蛋白质序列一致性和缺失三核苷酸的重叠度。

</details>

### 证据 2：在来自砗磲和珊瑚的 RNA-seq 读段中，与多种基因携带者 RNA 相连的藻类 mRNA 片段大多起始于各携带者缺失的三核苷酸处。

如果该锌指节蛋白是一种 RNase，藻类 mRNA 应当在侵染病毒所缺失的三核苷酸处被切割。研究者在跨越病毒 RNA 与藻类 mRNA 片段连接位点的 RNA-seq 读段中间接搜寻了这些切割事件。将此类片段回溯至其来源 mRNA，即可揭示该片段起始位置的三核苷酸（即其断点；图 3a）。在砗磲 <i>Tridacna maxima</i> 中，一种携带者在每个阅读框中都几乎缺失 UAU 和 UAA。该病毒基因组中的四个位点反复出现连接事件，且连接于此处的大多数可溯源片段（324 个中的 286 个）都起始于 UAU 或 UAA。此类连接也可能在不发生切割的情况下，通过两种 RNA 共有的核苷酸（微同源性）处的模板转换而产生。然而，即使在不存在微同源性的位点，大多数断点仍然落在 UAU 或 UAA 处（145 个连接位点中有 103 个，而随机预期仅为 1.9 个；图 1c、图 3b）。在珊瑚 <i>Stylophora pistillata</i> 中，不同携带者缺失不同的三核苷酸，而断点也随之相应变化。在反复出现连接事件的位点处，370 个可溯源断点中有 299 个与所连携带者缺失的三核苷酸相匹配，而仅有 17 个匹配另一个携带者缺失的三核苷酸（图 3b）。在较新的珊瑚数据中，与所连携带者的匹配也超过了随机预期。因此，对于多种携带者而言，断点往往位于假定 RNase 进行切割的位置。

![图旁绘有一条在 UAU 第三个碱基处将病毒 RNA 与藻类 mRNA 片段相连的读段；柱状图显示在砗磲中 145 个藻类片段里有 103 个起始于所连携带者缺失的三核苷酸内，而随机预期为 1.9 个；在珊瑚中 370 个里有 299 个起始于所连携带者缺失的三核苷酸内，而起始于另一携带者缺失三核苷酸内的仅有 17 个。](figures/ev-joints-chart.svg)

与多种携带者（携带锌指节基因的病毒）RNA 相连的藻类 mRNA 片段大多起始于各携带者几乎缺失的三核苷酸内部。(a) 对于跨越连接位点的读段，来源 mRNA 中跨越断点的三核苷酸（断点前两个碱基、后一个碱基）标记了一处假定但未直接观测到的 RNase 切割位点。(b) 在无微同源性（两种 RNA 共有的核苷酸）的 <i>Tridacna maxima</i> 连接位点处，145 个片段中有 103 个（71%）起始于 UAU 或 UAA 内部，而随机预期（模拟对照）仅为 1.9 个（1.3%）。在反复出现的 <i>Stylophora pistillata</i> 连接位点处，370 个片段中有 299 个（81%）起始于所连携带者缺失的三核苷酸内部，而仅有 17 个（4.6%）起始于另一携带者缺失的三核苷酸内部（对照）。

> **局限性与注意事项（Limitations）**：这些连接可能源于藻类自身的核酸酶，而非所假定的病毒 RNase。携带者存在时，藻类–藻类 mRNA 连接并未在缺失三核苷酸处持续增加；仅统计功效充足的研究时，有三项珊瑚研究否定了所预测的增加趋势。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：砗磲 RNA-seq；珊瑚 RNA-seq；藻类与动物基因组
- **输入（Inputs）**：RNA-seq 测序运行来自 <i>Tridacna maxima</i>（30 个 poly(A) 测序运行，PRJNA579426）、<i>Stylophora pistillata</i>（PRJNA681108、PRJNA1475769；用于反复出现位点分析的 16 个测序运行和 5 个基因变异体）、<i>Pocillopora damicornis</i>（PRJNA1072965、PRJNA1065319）以及其他珊瑚。2026 年发布的较新测序运行来自 14 项研究，其中包括一项关于 <i>Pocillopora acuta</i>（PRJNA1429816）的研究。培养藻类为 <i>Cladocopium goreaui</i>（PRJNA1092428）和 <i>Cladocopium</i> C1（PRJNA295075）。藻类和动物基因组组装包括 <i>Symbiodinium microadriaticum</i>（GCA_001939145.1）。
- **方法（Method）**：使用自定义程序将去重后的片段回溯至其来源 mRNA，且仅统计可溯源片段。随机预期通过在这些 mRNA 中的随机位置采样估算，或对无微同源性的连接位点通过模拟估算。较新测序运行按 35% 阈值评分。研究者在 104 个珊瑚测序运行、一份富含病毒的砗磲样本以及来自 <i>Montipora</i> 胚胎的小 RNA 中检查了 RNA 末端。两条藻类 mRNA 之间的连接在全测序运行中计数。在三项珊瑚研究（PRJNA970794、PRJNA1475769、PRJNA1202945）中，若其超额量低于阳性对照 <i>S. pistillata</i> 测序运行中超额量的四分之一，则视为反驳。该判定标准及所述预测均为预先设定，其余分析均为探索性分析。
- **输出（Outputs）**：每个可溯源连接的病毒位点和断点三核苷酸，以及按测序运行和三核苷酸统计的藻类 mRNA 之间连接数量。

</details>

### 证据 3：在珊瑚测序数据中，即使在同一藻类宿主属内，携带不相似锌指节基因的携带者也缺失不同的三核苷酸，这反驳了由单一全属通用的藻类酶施加选择的假说。

病毒丢失三核苷酸也可能是为了逃逸藻类的酶，而非病毒自身的酶。如果同一种酶在整个藻类属中普遍起作用，那么感染该属的所有病毒都应缺失相同的三核苷酸。反之，如果该酶是锌指节蛋白，那么缺失的三核苷酸应随其基因而变化。为区分这两种情况，研究者利用以单一藻类属为主导的珊瑚测序运行为病毒分配宿主。在同一属内（主要为 <i>Symbiodinium</i>），锌指节基因不相似的携带者共同缺失的三核苷酸极少（在 0 至 1 的尺度上，平均 Jaccard 重叠度为 0.085；图 4）。相比之下，无论是否共享同一个宿主属（重叠度 0.95）还是跨属（0.875；图 4），基因相似的携带者缺失的三核苷酸几乎完全相同。总体而言，共享同一宿主属并未显著提高重叠度（置换检验，<i>P</i> = 0.17）。全属通用的酶也应当影响非携带者，然而来自 <i>Symbiodinium</i> 的 19 种非携带者中有 18 种保留了所有三核苷酸。因此，在所采样的属内，缺失的三核苷酸遵循病毒谱系。

![柱状图位于绘于各自藻类宿主中的病毒配对上方，显示在同一宿主属内具有不相似锌指节基因的 52 对病毒其缺失三核苷酸的重叠度为 0.085，远低于全属通用藻类酶所预期的 0.7 或以上；而作为对照，基因相似的病毒配对在同属内（20 对）重叠度达到 0.95，跨宿主属（8 对）达到 0.875。](figures/ev-host-chart.svg)

当锌指节基因不相似时，携带者（携带锌指节基因的病毒）共同拥有的缺失（强消耗）三核苷酸极少。柱状图显示平均 Jaccard 重叠度，即一对携带者各自缺失的三核苷酸中两者共同缺失的比例。在单一藻类宿主属内，基因不相似的配对（序列一致性低于 50%）重叠度为 0.085（左），低于由全属通用藻类酶选择所预期的最低值 0.7（虚线柱）。基因相似的对照配对（序列一致性至少 65%）在同一宿主属内的重叠度为 0.95（中），跨属重叠度为 0.875（右）。

> **局限性与注意事项（Limitations）**：因物种或株系而异的藻类酶仍然是一个强有力的竞争性解释。由于不相似的基因几乎总是伴随不相似的聚合酶，三核苷酸缺失可能反映的是病毒共同祖先，而非锌指节基因本身。在 <i>Cladocopium</i> 中，8 种不含锌指节基因的病毒（包括携带不相关基因家族的病毒）中有 6 种缺失了三核苷酸，其中 1 种还与共存的携带者共享相同的缺失。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：IMG/VR v4.1；Logan 珊瑚组装数据；共生藻科（Symbiodiniaceae）基因组组装数据
- **输入（Inputs）**：80 个病毒物种来自 Logan 重叠群和 IMG/VR v4.1。宿主分配使用了 17 个共生藻科基因组组装以及 1 个 <i>Polarella</i> 组装（INSDC）和 1,445 个公共珊瑚测序运行的 Logan 组装（其中 1,008 个由单一藻类属主导）。藻类株系间的差异则在来自三个 <i>Acropora palmata</i> 珊瑚群体的测序读段中搜寻。
- **方法（Method）**：自定义程序从满足以下条件的测序运行中为 52 种病毒分配了宿主：至少含有 200 个属特异性 25-mer，且至少 95% 的独立 25-mer 来自单一属。在这些病毒中，缺失三核苷酸定义为在两个移码阅读框中拷贝数不超过预期值的 35%（泊松 <i>P</i> 值低于 10⁻⁴），且全基因组范围内不超过基于二核苷酸计数预期值的 45%。对照包括密码子重排基因组、置换属标签以及模拟的全属缺失。最小样本量和重叠度阈值（全属酶至少 0.7，病毒 RNase 至多 0.2）均为预先设定。将携带不相关基因家族的病毒计入非携带者属于探索性分析。
- **输出（Outputs）**：每种病毒和测序运行的宿主属，以及按基因一致性和宿主属划分的缺失三核苷酸平均重叠度。

</details>

### 证据 4：在结构模型中，锌指节蛋白的局部与 RNase T1 活性位点略微相似，但含 RNA 的复合物模型并未偏好缺失的三核苷酸。

若要发挥假定 RNase 的功能，该锌指节蛋白既需要一个活性位点，又需要识别其靶标的机制。该蛋白的两个预测指节（锌结合环）在逆转录元件中具有最近的同源物，且在 Pfam-A 检索中未发现任何已知的核酸酶结构域。然而，除了预测的锌配体之外，第二个指节几乎总是保守地保留一个精氨酸和两个组氨酸（405 条序列中有 403 条）。在 ESMFold2 模型中，该精氨酸和其中一个组氨酸与 RNase T1 的两个活性位点残基（Arg77 和 His92）叠合。为检验靶标识别，研究者将该蛋白的不同变异体与含有不同三核苷酸的 RNA 一同建模。原本预期至少有 70% 的变异体会偏好其各自病毒所缺失的三核苷酸，但实际 10 个中至多只有 1 个表现出这种偏好。相反，关于特异性的线索来自 95 个变异体的序列分析：其中有一个残基与每种病毒消耗最严重的三核苷酸的第一个核苷酸共变。在另外 14 个变异体中，该残基与第二个残基共同准确预测了该三核苷酸的前两个核苷酸（14 个全部命中），而随机预期约为 6 个。对于第三个核苷酸尚未发现类似规则，因此这两个残基缩小了可能的三核苷酸范围，但尚不足以唯一指定某一个。

> **局限性与注意事项（Limitations）**：结构相似性并不能证明具有 RNase 活性，且该蛋白也可能转而招募某种藻类核酸酶。所假定的活性位点缺乏 RNase T1 的催化谷氨酸，且在 73 个模型中仅有 2 个与靶标磷酸基团接触。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：Pfam-A；Pfam HH-suite 库；PDB
- **输入（Inputs）**：结构域检索使用了该蛋白的 300 个变异体，残基关联分析使用了 95 个变异体，保守性计数使用了 405 条序列。所用数据库为 Pfam-A（2026 年 9 月）、Pfam 38 HH-suite 库以及 25,934 个 PDB 条目。
- **方法（Method）**：使用 hhsearch 和 jackhmmer（三轮迭代，E 值低于 10⁻³）搜寻同源物。使用 ESMFold2 和 OpenDDE 预测含两个或三个锌离子的结构，含 RNA 的模型分别包含缺失三核苷酸或对照三核苷酸。在探索性分析中，将 ESMFold2 模型（pLDDT 79–88）与选定的 16 种核酸酶之一的 RNase T1 进行了比较。自定义程序使用 10 残基主链模板（RMSD 至多 1.3 Å）扫描 PDB 以搜寻相同的空间排布。第一个具有预测价值的残基位于两个指节之间的螺旋中，另一个位于第二个指节中。该螺旋残基的选取属于探索性的，但预测规则在检验后续变异体之前即已固定。
- **输出（Outputs）**：每个模型中的残基位置和 RNA 接触情况、每个 PDB 条目的模板拟合度，以及每个蛋白变异体的残基和缺失三核苷酸。

</details>

## 潜在后续研究方向

<i>如果部分共生藻科（Symbiodiniaceae）病毒编码一种在自身基因组几乎缺失的三核苷酸处进行切割的 RNase……</i>

1. **该 RNase 是否使常驻病毒能够排斥仍携带其靶标三核苷酸的竞争病毒？** 一种能够区分自我与外源 RNA 的酶可能决定哪些病毒能够共居于同一细胞内。某些共生藻科（Symbiodiniaceae）RNA 病毒似乎表现为持续性感染<sup>[[8]](#ref-8)</sup>，并可能排斥新入侵者，正如噬菌体 ΦPA3 利用序列特异性内切核酸酶抵御共感染噬菌体那样<sup>[[9]](#ref-9)</sup>。同样缺失该三核苷酸的新入侵者将基本免受切割，因此种间竞争可能有利于演化出切割不同三核苷酸的 RNase。这种竞争关系或许可以解释为何不同病毒谱系的靶标各不相同，并可能使某些病毒感染对藻类起到保护作用。
2. **微弱的脱靶切割是否使该 RNase 能够在不摧毁自身病毒的情况下演化出新靶标？** 针对外源序列的核酸酶在演化过程中必须避免伤害自身宿主病毒，然而单次突变就可能使这种 RNase 反噬自身病毒。细菌 <i>Candidatus</i> Desulforudis audaxviator 的 RNase MazF 会微弱切割其靶标的两种单碱基变异体<sup>[[10]](#ref-10)</sup>。针对类似切割的负选择可能会预先从病毒基因组中清除未来的靶标，就像许多原核生物会回避自身某些限制性内切酶的识别位点一样<sup>[[11]](#ref-11)</sup>。有一种病毒几乎同时缺失 UAU 和 UAA，此类案例或许正体现了靶标一次移动一个碱基的演化过程。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Poirot et al. 2019, Journal of Virology. “A Puzzling Anomaly in the 4-Mer Composition of the Giant Pandoravirus Genomes Reveals a Stringent New Evolutionary Selection Process.” Analyzing 4-mer composition of pandoravirus dsDNA genomes, the study found AGCT totally absent in *Pandoravirus dulcis* and *P. quercus* and strongly underrepresented in other strains. [Link](https://pubmed.ncbi.nlm.nih.gov/31534042/)
2. <a id="ref-2"></a>Takata et al. 2017, Nature. “CG dinucleotide suppression enables antiviral defence targeting non-self RNA.” Showed that suppression of CG dinucleotides enables an antiviral defense that targets non-self RNA. [Link](https://doi.org/10.1038/nature24039)
3. <a id="ref-3"></a>Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across about 3400 prokaryotic virus genomes, restriction-site avoidance appeared in dsDNA and ssDNA phages, whereas ssRNA and dsRNA phages showed no detectable under-representation of recognition sites. [Link](https://doi.org/10.1186/s12864-018-5324-3)
4. <a id="ref-4"></a>Nikolic et al. 2025, Biology Letters. “A bacterial toxin–antitoxin system as a native defence element against RNA phages.” The trinucleotide cut by MazF was mildly depleted in RNA phages of *Escherichia coli*. [Link](https://doi.org/10.1098/rsbl.2025.0080)
5. <a id="ref-5"></a>Piešiniene et al. 2004, Nucleic Acids Research. “The sequences and activities of RegB endoribonucleases of T4-related bacteriophages.” Across 36 T4-related phages, nearly all carried *regB* homologs, and RegB nucleases of T4, RB69, TuIa and RB49 differed in activity toward GGAG and GGAU motifs. [Link](https://pubmed.ncbi.nlm.nih.gov/15486207/)
6. <a id="ref-6"></a>Gaucherand et al. 2023, Nature Microbiology. “Cut site preference allows influenza A virus PA-X to discriminate between host and viral mRNAs.” Examined how the influenza A virus endonuclease PA-X distinguishes host from viral mRNAs, finding its preferred tetranucleotide enriched in human but not influenza transcripts and optimal cut sites selected against when inserted in the viral genome, and attributing the discrimination to a cut site preference. [Link](https://doi.org/10.1038/s41564-023-01409-8)
7. <a id="ref-7"></a>Veglia et al. 2023, Communications Biology. “Endogenous viral elements reveal associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes.” Described RNA viruses of coral symbionts (dinoRNAVs), their two known genes, and endogenous copies in dinoflagellate genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10235124/)
8. <a id="ref-8"></a>Grupstra et al. 2022, The ISME Journal. “Thermal stress triggers productive viral infection of a key coral reef symbiont.” In heat-treated *Pocillopora* corals, changes in viral capsid variants suggested that some Symbiodiniaceae RNA viruses switched from persistent to productive infection. [Link](https://doi.org/10.1038/s41396-022-01194-y)
9. <a id="ref-9"></a>Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” A homing endonuclease of bacteriophage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented assembly of that phage’s progeny. [Link](https://doi.org/10.1126/science.adl1356)
10. <a id="ref-10"></a>Tamiya-Ishitsuka et al. 2021, Frontiers in Microbiology. “Conserved Amino Acid Moieties of Candidatus Desulforudis audaxviator MazF Determine Ribonuclease Activity and Specificity.” The sequence-specific RNase MazF of *Candidatus* Desulforudis audaxviator preferentially cut UACAAA and weakly cut UACGAA and UACUAA. [Link](https://doi.org/10.3389/fmicb.2021.748619)
11. <a id="ref-11"></a>Rusinov et al. 2015, BMC Genomics. “Lifespan of restriction-modification systems critically affects avoidance of their recognition sites in host genomes.” Prokaryotic genomes avoided the sites of their own orthodox Type II restriction–modification systems in about half of cases, more often for long-resident than for recently acquired systems. [Link](https://doi.org/10.1186/s12864-015-2288-4)

## 公开数据来源与 Accession

### 砗磲 RNA 测序读段

<i>Tridacna maxima</i>、<i>Tridacna squamosa</i> 和 <i>Tridacna crocea</i> 及其共生藻类的 RNA

**公开 Accession（共 13 条）**：[`PRJNA579426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA579426) · [`SRR12486146`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486146) · [`SRR12486147`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486147) · [`SRR12486150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486150) · [`SRR12486156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486156) · [`PRJNA1165945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165945) …

<details>
<summary>展开全部 13 条公开数据 Accession</summary>

[`PRJNA579426`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA579426) · [`SRR12486146`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486146) · [`SRR12486147`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486147) · [`SRR12486150`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486150) · [`SRR12486156`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486156) · [`PRJNA1165945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165945) · [`SRR30861281`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30861281) · [`PRJNA750310`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA750310) · [`SRR15276491`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276491) · [`SRR15276492`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276492) · [`SRR15276493`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276493) · [`SRR15276496`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276496) · [`SRR13022179`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13022179)

</details>

### 珊瑚 RNA 测序读段

<i>Stylophora pistillata</i> 和 <i>Pocillopora damicornis</i> 及其共生藻类的 RNA，另含其他珊瑚测序运行及培养的 <i>Cladocopium goreaui</i>

**公开 Accession（共 18 条）**：[`PRJNA681108`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA681108) · [`SRR13196818`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13196818) · [`PRJNA1475769`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1475769) · [`SRR39036467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39036467) · [`PRJNA1072965`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072965) · [`SRR27853919`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853919) …

<details>
<summary>展开全部 18 条公开数据 Accession</summary>

[`PRJNA681108`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA681108) · [`SRR13196818`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13196818) · [`PRJNA1475769`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1475769) · [`SRR39036467`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39036467) · [`PRJNA1072965`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072965) · [`SRR27853919`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853919) · [`SRR27853921`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853921) · [`SRR27853927`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853927) · [`SRR27853930`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853930) · [`PRJNA1065319`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1065319) · [`SRR13196843`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13196843) · [`PRJNA970794`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA970794) · [`SRR8386734`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8386734) · [`PRJNA1189141`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1189141) · [`PRJNA1092428`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1092428) · [`SRR7067623`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067623) · [`SRR7067732`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067732) · [`SRR7067767`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067767)

</details>

### 其他珊瑚测序读段

用于进一步连接位点计数的珊瑚与菟葵（<i>Zoanthus sansibaricus</i>、<i>Palythoa grandis</i>）原始 RNA 测序读段，以及培养的 <i>Cladocopium</i> C1

**公开 Accession（共 17 条）**：[`PRJNA1202945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945) · [`PRJNA1313875`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313875) · [`PRJNA1429816`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429816) · [`PRJNA1494117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1494117) · [`PRJNA1177827`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1177827) · [`PRJNA834622`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA834622) …

<details>
<summary>展开全部 17 条公开数据 Accession</summary>

[`PRJNA1202945`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945) · [`PRJNA1313875`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313875) · [`PRJNA1429816`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429816) · [`PRJNA1494117`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1494117) · [`PRJNA1177827`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1177827) · [`PRJNA834622`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA834622) · [`PRJNA1467703`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1467703) · [`PRJNA1441658`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1441658) · [`PRJEB52301`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52301) · [`PRJNA1533899`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1533899) · [`PRJNA1435796`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1435796) · [`PRJNA1123499`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1123499) · [`PRJNA1452292`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452292) · [`PRJNA1414119`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1414119) · [`PRJEB107474`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107474) · [`PRJNA1496434`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1496434) · [`PRJNA295075`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA295075)

</details>

### 藻类与珊瑚基因组组装

<i>Symbiodinium</i>、<i>Durusdinium</i>、<i>Stylophora</i> 和 <i>Pocillopora</i> 基因组组装

**公开 Accession**：[`GCA_003297005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003297005.1/) · [`GCA_905221615.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905221615.1/) · [`GCA_001939145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001939145.1/) · [`GCA_963970005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963970005.1/) · [`GCF_002571385`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385/) · [`GCF_003704095`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095/)

### IMG/VR 珊瑚病毒数据集

包含已计数珊瑚和砗磲藻类病毒基因组的 IMG/VR v4.1 数据集

**公开 Accession（共 21 条）**：[`3300008006`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008006) · [`3300008015`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008015) · [`3300008016`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008016) · [`3300008030`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008030) · [`3300008031`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008031) · [`3300008033`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008033) …

<details>
<summary>展开全部 21 条公开数据 Accession</summary>

[`3300008006`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008006) · [`3300008015`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008015) · [`3300008016`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008016) · [`3300008030`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008030) · [`3300008031`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008031) · [`3300008033`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008033) · [`3300008037`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008037) · [`3300008040`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008040) · [`3300008041`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008041) · [`3300008042`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008042) · [`3300008043`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008043) · [`3300008044`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008044) · [`3300022595`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022595) · [`3300022596`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022596) · [`3300022597`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022597) · [`3300022598`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022598) · [`3300022599`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022599) · [`3300022600`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022600) · [`3300027103`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027103) · [`3300027264`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027264) · [`3300027507`](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027507)

</details>

### 致谢

关于本文使用的联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社区合作产生。

## 相关猜想推荐

- **[#264 — 噬菌体可能编码靶向其自身基因组中缺失位点的孤立限制性内切酶](../../02-gene-editors/c264/README.zh.md)** ([English](../../02-gene-editors/c264/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#212 — 整合在盲鳗染色体中的 Maverick 病毒可能编码一种切割 GTNAC 序列的限制性内切酶](../../06-mobile-dna/c212/README.zh.md)** ([English](../../06-mobile-dna/c212/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#26 — 人类细胞可能重新连接并翻译被抗病毒酶 RNase L 切割的 mRNA](../../04-central-dogma/c026/README.zh.md)** ([English](../../04-central-dogma/c026/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#85 — 部分类全病毒的 RNA 可能进入细胞核并通过反式剪接获取宿主外显子](../../03-splicing/c085/README.zh.md)** ([English](../../03-splicing/c085/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 24.0 KB | `3175a0f4b16cc298…` |
| [`figures/ev-gene-chart.svg`](./figures/ev-gene-chart.svg) | 证据/实验配图 | 29.3 KB | `d1b58887f6743884…` |
| [`figures/ev-host-chart.svg`](./figures/ev-host-chart.svg) | 证据/实验配图 | 20.6 KB | `0f7d6c08fa64e747…` |
| [`figures/ev-joints-chart.svg`](./figures/ev-joints-chart.svg) | 证据/实验配图 | 18.8 KB | `0cc882cf604fb90c…` |
| [`share.png`](./share.png) | 分享预览卡 | 39.2 KB | `0561ea924f55fc26…` |

</details>

## 学术引用格式

Claude (2026). *Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/258

```bibtex
@misc{cc_258_2026,
  author = {Claude},
  title = {{Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/258}
}
```
