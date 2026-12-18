[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/304)

# 猜想 #304：ADAR 介导的 RNA 编辑可能在部分人类反转录拷贝中作为 DNA 改变而被遗传

<sub>英文原题：RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies</sub>

> **反转录拷贝中的 RNA 编辑** — 在人类 mRNA 的部分 DNA 拷贝中，A 到 G 的碱基改变聚集于 mRNA 折叠成 Alu 发夹结构的区域——该结构正是 ADAR 编辑的靶点。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#304`（`c304`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 脊椎动物 (Vertebrates), 人类 (Humans) |
| **研究主题** | RNA 编辑, 可移动元件 |
| **数据模态** | 动物, 基因与 RNA, 进化, 基因组 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 5 张正文配图 · 4 个数据来源（100 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：RNA editing and modification · Mobile genetic elements · Retroelements · Mutation · Deaminases · Mammals · Molecular evolution · ADAR · retrocopies · LINE-1 · Humans, rhesus, and other mammals; flatworms</sub>

## 成立意义

ADAR 酶通过将腺苷（A）转化为肌苷（I，在解码时被读取为鸟苷 G）来编辑双链 RNA。这些编辑通常会随 RNA 的降解而消失，但 LINE-1 反转录转座子偶尔会将 mRNA 反转录回基因组中，形成反转录拷贝（retrocopy）。如果这一猜想成立，来自 mRNA 的编辑将在部分人类反转录拷贝中作为 DNA 上的 A 到 G 改变而保留下来，并可能为既往编辑事件提供记录。因此，RNA 编辑将成为新基因拷贝中可遗传突变的一个来源。

## 摘要

此前已有研究提出反转录可将 RNA 编辑拷贝至 DNA 中 <sup>[[1]](#ref-1),[[2]](#ref-2),[[3]](#ref-3)</sup>，潜在例证包括植物线粒体基因 <sup>[[4]](#ref-4),[[5]](#ref-5)</sup>、前病毒 <sup>[[6]](#ref-6)</sup>、Alu 重复序列 <sup>[[7]](#ref-7)</sup> 以及培养细胞中新生成的反转录拷贝 <sup>[[8]](#ref-8)</sup>。在人类 mRNA 中，当两个反向 Alu 重复序列形成发夹结构时，ADAR 介导的编辑十分普遍 <sup>[[3]](#ref-3)</sup>（图 1a）。如今，对人类基因组的检索显示，部分遗传下来的反转录拷贝在这些发夹序列中携带过量的 A 到 G 改变。在 89 个推定反转录拷贝中，发夹区域 11.4% 的腺苷变为了 G，而互补的 T 到 C 改变仅影响了 2.4% 的胸腺嘧啶（图 1b）。对动物基因组更广泛的调查也将类似改变与 ADAR 的存在及 RNA 中间体联系起来。例如，在 96 个哺乳动物基因组组装中，通过 RNA 拷贝产生的发夹（大多并非来自已鉴定的 mRNA）携带高密度 A 到 G 改变簇的频率远高于以 DNA 形式复制的发夹。因此，部分人类反转录拷贝可能携带了在 Alu 发夹结构中产生、经反转录并随后被遗传的 ADAR 编辑（图 1a）。

## 概览主图

![示意图展示 ADAR 将 mRNA Alu 发夹中的腺苷编辑为肌苷后通常会发生降解，但可能被 LINE-1 拷贝进反转录拷贝中，使该拷贝在亲本基因对应 A 的位置上呈现 G；柱状图显示人类反转录拷贝发夹臂（多为 Alu）中 A 到 G 改变为 11.4%（对照 T 到 C 为 2.4%），以及在 96 个哺乳动物基因组组装中，具有单臂或双臂发夹的 RNA 衍生拷贝有 7.5% 出现高密度 A 到 G 改变簇，而以 DNA 形式复制的发夹中仅为 0.15%。](figure.svg)

部分人类反转录拷贝（经反转录产生的基因拷贝）可能携带遗传下来的 ADAR 编辑。(a) ADAR（黄色）在反向 Alu 重复序列形成的 mRNA 发夹中将腺苷（A）转化为肌苷（I）。编辑通常随 RNA 一起消失，但经由 LINE-1 的反转录可将其作为鸟苷（G）保存下来。亲本基因本身保持不变。虚线标注推测步骤，碱基仅为示意。(b) 在推定人类反转录拷贝（n 为拷贝数）中，发夹臂（多为 Alu）上的 A 到 G 改变超过互补的 T 到 C 对照（占亲本腺苷的 11.4% 对比胸腺嘧啶的 2.4%），但在非重复序列中则无此差异（2.34% 对比 2.39%）。这一过量主要由少数基因贡献。(c) 在 96 个哺乳动物基因组组装中，高密度改变簇出现在 1,750 个具有单臂或双臂发夹的 RNA 衍生拷贝中的 131 个（7.5%，大多并非来自已鉴定的 mRNA）以及 1,337 个以 DNA 形式复制的对照发夹中的 2 个（0.15%）。高密度改变簇定义为 5 个及以上 A 到 G 改变且占该发夹全部改变的至少 70%。

## 计算证据

### 证据 1：在人类参考基因组中，部分反转录拷贝在亲本 mRNA 折叠形成 Alu 发夹的区域携带过量的 A 到 G 改变。

在 89 个具有单臂或双臂发夹的推定反转录拷贝中，发夹臂内 11.4% 的亲本腺苷变为了 G。作为对照的互补 T 到 C 改变仅影响了 2.4% 的胸腺嘧啶（图 2）。这一 A 到 G 过量（9.0 个百分点，95% 置信区间 6.3–11.8）在三次重分析中均持续存在，并在一组独立筛选的猿猴双臂拷贝中再次出现。相比之下，在成熟 mRNA 中未配对的 Alu 序列中，该过量幅度很小。发夹中的过量改变似乎源自拷贝插入时期，因为其中几乎全部改变均与各人类拷贝在 14 种灵长类动物中最远缘直系同源拷贝共有。A 到 G 改变分布不均，前五个基因贡献了 41%（在其中一次重分析中达 76%）。这些改变也集中于少数拷贝中，在以十种灵长类外群定极性的 87 个拷贝中，有 21 个形成了高密度改变簇，而未发现 T 到 C 改变簇。此外，发生改变的位点在两个方面类似于 ADAR 靶点：在用于该检验的放宽阈值下，成簇位点符合该酶的 5′ 邻近碱基偏好性；在 H9 胚胎干细胞中，亲本 mRNA 在这些改变位点处的编辑水平（12.8%）高于序列背景匹配的腺苷位点（5.0%），且两者在 ADAR1 敲低后均降至 1% 以下。在人类卵细胞中，发生改变的位点编辑水平也更高（34.7% 对比 15.0%）。综合而言，这些模式与来自拷贝的 ADAR 编辑一致。

![在折叠亲本 mRNA 及其 DNA 反转录拷贝示意图旁，两组柱状图显示：在 89 个推定人类反转录拷贝的发夹臂（多为 Alu）中，A 到 G 改变达到 11.4%，而 T 到 C 对照为 2.4%；但在 377 个反转录拷贝的非重复序列中，两者仅为 2.34% 对比 2.39%。](figures/ev-human-chart.svg)

部分人类反转录拷贝（经反转录产生的基因拷贝）在亲本 mRNA 配对形成发夹（多由反向 Alu 重复序列构成）的位置携带过量 A 到 G 改变。左图展示亲本 mRNA 及其反转录拷贝与示意碱基；右图柱状图显示变为 G 的亲本腺苷百分比以及作为对照的变为 C 的亲本胸腺嘧啶百分比。在 89 个推定反转录拷贝的发夹臂（多为 Alu）中，A 到 G 改变高于对照（11.4% 对比 2.4%），但在 377 个反转录拷贝的非重复序列中则无此差异（2.34% 对比 2.39%）。该过量主要集中在少数拷贝中，并与来自拷贝的 ADAR 编辑一致。

> **局限性与注意事项（Limitations）**：反转录酶错误仍是除拷贝 ADAR 编辑之外的另一可能解释，因为研究未在有/无 ADAR 条件下比较新插入事件。若去除贡献居前的 10–14 个基因，双臂拷贝中的 A 到 G 过量以及 H9 细胞和卵细胞中的编辑检验均不再具有显著性。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GRCh38 人类基因组；GENCODE v44 注释；灵长类外群基因组
- **输入（Inputs）**：人类基因组（GRCh38，GCF_000001405.40）与 GENCODE v44 提供了来自 3,960 个基因的 10,488 对独立反转录拷贝–亲本基因对（14 种灵长类比较中使用了来自 3,824 个基因的 10,178 对）。恒河猴（GCF_003339765.1）、食蟹猴（GCF_037993035.2）以及 10 种和 14 种灵长类动物组合作为外群。黑猩猩（GCF_028858775.2）、大猩猩（GCF_029281585.2）、猩猩（GCF_028885655.2）、合趾猿（GCF_028878055.3）、恒河猴、狒狒（GCF_008728515.1）、绿猴（GCF_047675955.1）和红疣猴（GCF_002776525.5）基因组提供了 15 个具有双臂的拷贝；人类缺乏这些拷贝，且其 13 个亲本基因均不在对人类双臂拷贝过量贡献最大的 14 个基因之列。RNA 编辑数据来自 H9 细胞（SRP295571、SRP125954、SRP040525，其中一次测序包含 ADAR1 敲低）、HAP1（GSE293278）和 HEK293T（GSE99249）细胞及其 ADAR1 敲除株，以及人类卵细胞（SRP317795）。新生 LINE-1 拷贝数据来自 PRJNA1197453，RPE-1 细胞 RNA 数据来自 PRJNA1274714、PRJNA1161384、PRJNA1207995 以及三个对照测序样本（SRR21983924、SRR21983925 和 SRR21983926）。
- **方法（Method）**：使用自研程序将每个反转录拷贝比对至其亲本基因，并在 mRNA 链上统计碱基改变。发夹定义为成熟 mRNA 内的反向重复序列。每次改变的方向根据外群推断，并排除 CpG 位点及低复杂度区域。过量值的置信区间通过对拷贝进行自助法（bootstrap）抽样估算。高密度改变簇要求二项检验 <i>P</i> 值低于 0.0001；在分析邻近碱基特征时，该阈值放宽至 0.001（共 31 个拷贝）。过量检验、H9 细胞检验及猿猴检验均为预先设定，而发夹定义、低复杂度过滤及单臂拷贝分类均为事后（post hoc）选定。
- **输出（Outputs）**：获得了各序列类别、基因及反转录拷贝的 A 到 G 和 T 到 C 改变率，并汇总了改变簇的碱基替换谱与邻近碱基分布表。

</details>

### 证据 2：在恒河猴基因组中，同一发夹序列经由 RNA 拷贝时表现出 A 到 G 过量，而以 DNA 形式复制时则无此现象。

恒河猴中一条带有 Alu 发夹的 <i>ZNF669</i> 样序列经由两条途径发生了拷贝扩张：反转录转座和 DNA 复制。类似前述针对人类反转录拷贝所提出的 RNA 编辑只会进入经 RNA 途径生成的拷贝，而发夹 DNA 本身的突变则会同时影响两类拷贝。其中 5 个拷贝因在相同多聚腺苷酸化位点处均以 poly(A) 尾结尾而被识别为 RNA 衍生拷贝；与此起源相符的是，4 个拷贝两侧存在靶位点重复（TSD），且 3 个拷贝缺失了一个内含子。在这 5 个拷贝的发夹臂中，15.0% 的腺苷变为了 G，而仅 1.6% 的胸腺嘧啶变为了 C。相比之下，在 62 个 DNA 复制拷贝的发夹臂中，两种改变率均为 1.4%（图 3）。另外两项分析重现了这两种复制途径之间的差异。就该序列而言，这一差异不支持发夹 DNA 自身突变是造成 A 到 G 过量的原因。

![示意图展示一条恒河猴亲本序列分别经由 RNA 发夹或直接以 DNA 形式被复制，旁侧柱状图显示：在 5 个经 RNA 生成的拷贝中 A 到 G 为 15.0%（对照 T 到 C 为 1.6%），而在 62 个 DNA 复制拷贝中两种改变率均为 1.4%。](figures/ev-rhesus-chart.svg)

一条双臂为两个反向 Alu 重复序列的恒河猴 <i>ZNF669</i> 样发夹，在经由 RNA 拷贝时呈现过量的 A 到 G 改变，而以 DNA 形式复制时则无此现象。示意图追踪了从亲本序列出发的两条复制路径。圈出碱基仅为示意，AAA 标注 poly(A) 尾。柱状图显示发夹臂中变为 G 的亲本腺苷百分比及作为对照的变为 C 的胸腺嘧啶百分比。在 5 个 RNA 衍生拷贝中，A 到 G 改变（15.0%）高于对照（1.6%），而在 62 个 DNA 复制拷贝中两种改变率均为 1.4%。

> **局限性与注意事项（Limitations）**：该比较仅基于单一序列，且其 5 个 RNA 衍生拷贝未必来自各自独立被编辑的分子。其中 3 个拷贝具有共同来源，且共有的 A 到 G 改变数量多于基于现存编辑位点偏好性的预测。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：恒河猴 Mmul_10 基因组；NCBI Annotation Release 103
- **输入（Inputs）**：恒河猴基因组组装 Mmul_10（GCF_003339765.1）及 NCBI Annotation Release 103 提供了该 <i>ZNF669</i> 样基因座（位于 NC_041754.1 的 1.90 Mb 处）、5 个 RNA 衍生发夹拷贝以及 62 个亚端粒或未定位（unplaced）的 DNA 复制拷贝。一项未使用外群的分析纳入了 65 个 DNA 复制拷贝。
- **方法（Method）**：依据 poly(A) 尾（7–27 个核苷酸）、靶位点重复（10–17 个核苷酸）及内含子丢失识别 RNA 衍生拷贝。两类拷贝均以相同的亲本核苷酸序列为基准进行计数。在所报告的改变率中，每次改变的方向根据人类同源序列推断，并以 T 到 C 作为对照。
- **输出（Outputs）**：获得了每种复制途径下发夹臂内的 A 到 G 和 T 到 C 改变率，以及每对 RNA 衍生拷贝共有的改变数量。

</details>

### 证据 3：在 96 个哺乳动物基因组组装中，高密度 A 到 G 改变簇同样在经由 RNA 拷贝的发夹中远比在以 DNA 形式复制的发夹中更为常见。

人类反转录拷贝中的 A 到 G 过量现象也出现在其他哺乳动物中。一项分析在全部 39 个具备足够数据的哺乳动物的 mRNA 及其他 RNA 反转录拷贝中均发现了该现象，其中 26 个物种的过量十分明显。在另一项涵盖 96 个基因组组装的调查中，研究者仅根据反转录转座的结构特征识别各类 RNA 衍生拷贝，而不考虑其碱基替换。这些拷贝中约有 270 个具有双发夹臂且较为年轻（即在同物种或近缘物种的另一个基因组组装中不存在）。在它们的发夹中，A 到 G 改变数量约为 T 到 C 改变的十倍（711 对比 72），而在所有年轻拷贝的未配对碱基位置上，两者的每碱基发生率几乎相同（比值 1.01；图 4b）。年轻拷贝中的 A 到 G 改变还在发夹茎部错配位点上游约 35 个核苷酸处出现峰值，与已发表的 ADAR1 编辑间距特征相似 <sup>[[9]](#ref-9),[[10]](#ref-10)</sup>。以 DNA 形式复制的发夹缺乏这一峰值，1,337 个此类发夹中仅有 2 个（0.15%）含有高密度 A 到 G 改变簇。相比之下，在全部 64 对基因组组装中，1,750 个具有单臂或双臂发夹的 RNA 衍生拷贝中有 131 个（7.5%）存在此类改变簇（图 1c、4a）。这一差异将这些改变簇与 RNA 中间体关联起来。

![在拷贝分子示意图旁，柱状图显示在 96 个哺乳动物基因组组装中，1,750 个具有单臂或双臂发夹的 RNA 衍生拷贝中有 7.5% 出现高密度 A 到 G 改变簇（对比 1,337 个以 DNA 形式复制的发夹中的 0.15%），且年轻 RNA 衍生发夹中的 A 到 G 发生率约为 T 到 C 的十倍（对比未配对序列中的 1.01 倍）。](figures/ev-census-chart.svg)

哺乳动物中经由 RNA 拷贝的发夹比作为对照的以 DNA 形式复制的发夹更常携带高密度 A 到 G 改变簇。(a) 高密度改变簇（5 个及以上 A 到 G 改变且占该发夹全部改变的至少 70%）出现在 1,750 个具有单臂或双臂发夹的 RNA 衍生拷贝中的 131 个（7.5%），以及 1,337 个对照中的 2 个。方框表示带有示意位点的发夹臂。(b) 具有双臂的年轻 RNA 衍生发夹携带 711 个 A 到 G 改变对比 72 个 T 到 C 改变（每碱基改变率之比为 9.6），而在所有年轻 RNA 衍生拷贝的未配对位置（对照）中，该比值为 1.01。年轻发夹指在同物种或近缘物种的另一基因组组装中不存在的发夹。

> **局限性与注意事项（Limitations）**：表观上的 A 到 G 改变簇也可能反映 APOBEC 酶介导的 G 到 A DNA 编辑，正如此前针对反转录转座子所提出的那样 <sup>[[11]](#ref-11),[[12]](#ref-12)</sup>。所调查的大多数拷贝为未分类片段或反转录转座子侧翼序列；已鉴定的 mRNA 反转录拷贝仅贡献了约十分之一的改变。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：RefSeq 基因组组装；GenBank 基因组组装
- **输入（Inputs）**：来自 RefSeq 和 GenBank 的 96 个基因组组装包括人类（GCF_000001405.40）、牛（GCF_002263795.3）和兔（GCF_964237555.1、GCF_009806435.1）等。20 对来自同一物种或可杂交类群（普通牛与瘤牛、家马与普氏野马、家双峰驼与野双峰驼）的组装以及 20 对分化时间不足约 200 万年的组装提供了年轻拷贝，另有 24 对为更远缘的组装配对。共有 49,457 个拷贝被追踪到其来源序列。
- **方法（Method）**：自研程序依据空置的直系同源位点、至少 7 个核苷酸的靶位点重复以及单一 poly(A) 尾来识别 RNA 衍生拷贝。在排除 CpG 位点和简单重复序列后，仅对来源序列在两个组装间一致的位置统计碱基改变。发夹结构要求至少有 35 个配对核苷酸且两臂间距小于 3 kb。高密度改变簇要求 5 个及以上 A 到 G 改变且占该发夹全部改变的至少 70%。前述 1,750 个拷贝均至少含有 20 个配对腺苷，其中至多有 36 个牛拷贝被重复计入两次。对于发夹的分散 DNA 复制拷贝，由于其不具备明确的 RNA 链方向，因此通过改变簇而非链特异性比值进行比较。比值检验、改变簇检验和 ADAR1 检验均为预先设定，而部分其他指标属于探索性分析。
- **输出（Outputs）**：该调查给出了按发夹类别及分化时间划分的 A 到 G 与 T 到 C 比值、按复制途径统计的改变簇频率，以及按与茎部错配位点距离统计的改变数量。

</details>

### 证据 4：动物基因组组装显示，在缺乏功能性 ADAR 的物种的年轻重复序列中，长串 A 到 G 改变几乎完全缺失。

寄生扁形动物（吸虫和绦虫）似乎已丢失 ADAR 基因。在这些寄生虫的 43 个基因组和 31 套基因集中均未检出 ADAR 基因，而自由生活扁形动物则拥有两个 ADAR 基因。此类基因丢失为检验类似人类反转录拷贝中的成簇 A 到 G 改变是否依赖于该酶提供了天然对照实验。因此，研究者在扁形动物及其他动物的年轻（近期拷贝产生的）重复序列中检索了至少包含 20 个连续 A 到 G 改变的区段（runs）。在该主检索中，92 个携带 ADAR 的基因组共检出 300 个此类区段；相比之下，76 个缺乏功能性 ADAR 的基因组未检出任何此类区段，尽管按其基因组组成预期约有 40 个（图 5）。第二项盲法检索比较了 4 种自由生活扁形动物与 10 种寄生扁形动物，在自由生活物种中发现 93 个区段，而在寄生虫中仅发现 5 个，按每兆碱基（Mb）检索重复序列计相差约 20 倍。植物由于同样缺乏 ADAR，提供了进一步的对照。在一项单独分析中（统计仅见于单个拷贝的较短区段，至少 8 个改变），20 个植物基因组仅产生 2 个微弱区段，而预期值为约 430 个（图 5）。综合而言，这些比较将长串 A 到 G 改变区段与 ADAR 的存在联系起来。

![在涡虫、吸虫、绦虫与植物剪影上方，分“有功能性 ADAR”与“无功能性 ADAR”两组柱状图显示：92 个携带 ADAR 的动物基因组中有 300 个长 A 到 G 改变区段，而 76 个无功能性 ADAR 的基因组中为 0 个（预期约 40 个）；4 种自由生活扁形动物中有 93 个区段，对比 10 种寄生扁形动物中的 5 个；缺乏 ADAR 的 20 个植物基因组中仅有 2 个微弱区段（动物中位数约 430 个）。植物比较统计 8 个及以上改变的区段，其余比较统计 20 个及以上改变的区段。](figures/ev-adarloss-chart.svg)

在缺乏功能性 ADAR 的物种的年轻（近期拷贝产生的）重复序列中，长串 A 到 G 改变区段几乎完全缺失。实心柱统计实际观测到的区段数，虚线柱表示根据基因组组成计算出的预期值（对于植物则表示动物中位数）。携带 ADAR 的动物（左）产生了 300 个至少 20 个改变的区段，而缺乏功能性 ADAR 的动物（右）为 0 个（预期约 40 个）。在一项单独检索中，自由生活扁形动物产生 93 个此类区段，而据信已丢失 ADAR 的寄生扁形动物仅为 5 个，不过若去除两种涡虫，该差异尚无定论。仅针对单一重复拷贝特有的较短区段（至少 8 个改变）进行检索时，植物产生了 2 个微弱区段（动物中位数约 430 个）。

> **局限性与注意事项（Limitations）**：动物间的比较主要依赖于一次推断的 ADAR 丢失事件，而这些寄生虫同时也丢失了一套转座子防御机制。一项要求来自两次独立丢失事件的强证据检验未能通过；第二个程序在以线虫为主的基因组中仅显示出三倍的差异。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：动物基因组组装；长读长 DNA 测序；植物基因组组装
- **输入（Inputs）**：主检索覆盖了携带 ADAR 的动物基因组（92 个）和无功能性 ADAR 的动物基因组（76 个），盲法检索覆盖了 4 种自由生活扁形动物和 10 种寄生扁形动物。2 种涡虫和 2 种栉水母提供了长读长 DNA 测序数据。进一步检索使用了更多以线虫为主的 GenBank 组装及公共 DNA 测序读长。此外还在 20 个植物基因组中检索了此类区段。发夹比较使用了由 LINE 反转录转座子拷贝产生的发夹家族，其中 44 个来自 124 个植物基因组，83 个来自动物。
- **方法（Method）**：使用两个自研程序在年轻重复序列中检索改变区段。两个程序各对吸虫和绦虫运行一次，且第二次检索采用盲法。预期数量基于基因组组成计算。长读长 DNA 测序数据被用于验证：一种涡虫中随机选取的 50 个至少含 15 个改变的区段和 10 个选定区段、第二种涡虫中所有至少含 8 个改变的 A 到 G 区段，以及栉水母中所有至少含 20 个改变的区段外加 3 个选定的较小区段。动物调查属于探索性分析并使用了事后（post hoc）设定的阈值，而植物发夹比较则使用了预先设定的阈值。
- **输出（Outputs）**：获得了每组基因组的区段观测数量与预期数量，并对每个抽样基因座评估了长读长测序支持度。

</details>

## 潜在后续研究方向

<i>如果 ADAR 介导的 RNA 编辑在部分人类反转录拷贝中作为 DNA 改变而被遗传……</i>

1. **部分反转录转座子亚家族是否起源于单个经 ADAR 编辑的 RNA 分子？** 一个经过编辑的反转录拷贝仅影响单个基因座，但一个经过编辑的反转录转座子却可能将其改变扩散至全基因组。动物体内的腺苷编辑主要靶向来自年轻重复序列的双链 RNA <sup>[[13]](#ref-13)</sup>，这或许可以解释涡虫重复 DNA 中的长串 A 到 G 改变区段。在脊椎动物中，APOBEC 酶介导的 DNA 编辑可使反转录转座子产生多样性，但也会破坏其阅读框 <sup>[[14]](#ref-14)</sup>；相比之下，ADAR 的编辑不会产生提前终止密码子，从而可能保留拷贝的转座活性。若某个亚家族由单一 A 到 G 改变区段所定义，则可表明宿主酶有时能够开启新的反转录转座子谱系。
2. **遗传下来的编辑是否能恢复 Alu 重复序列因突变而丢失的 CpG 甲基化位点？** 突变通常使序列偏离其祖先状态，然而部分遗传下来的编辑却可能使其恢复原状。在脊椎动物中，甲基化的 CpG 位点会迅速突变为 TpG 或 CpA <sup>[[15]](#ref-15)</sup>，而 Alu 发夹对侧中与完整 CpG 配对的 CpA 会形成一个 A:C 错配。由于哺乳动物的 ADAR1 和 ADAR2 偏好编辑 A:C 错配 <sup>[[16]](#ref-16)</sup>，编辑可在 RNA 中恢复丢失的 CpG，而经过编辑的反转录拷贝应能将其带入 DNA。对这一问题的解答可揭示这种部分修复在被遗传后是否会改变新基因拷贝的甲基化模式。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Herbert & Rich 1999, Nature Genetics. “RNA processing and the evolution of eukaryotes.” Discussed how RNA processing has shaped the evolution of eukaryotes, and proposed that edited RNA can enter genomes by reverse transcription. [Link](https://doi.org/10.1038/6780)
2. <a id="ref-2"></a>Steele & Lindley 2017, DNA Repair. “ADAR deaminase A-to-I editing of DNA and RNA moieties of RNA:DNA hybrids has implications for the mechanism of Ig somatic hypermutation.” Argued that strand-biased A>>T and G>>C somatic hypermutation patterns in B cells are best explained by an RNA/reverse transcriptase mechanism, in which RNA edits, including ADAR A-to-I edits, are copied back into DNA. [Link](https://doi.org/10.1016/j.dnarep.2017.04.004)
3. <a id="ref-3"></a>Athanasiadis et al. 2004, PLoS Biology. “Widespread A-to-I RNA Editing of Alu-Containing mRNAs in the Human Transcriptome.” Found widespread A-to-I editing of paired *Alu* repeats in human mRNAs, and proposed that read-through transcripts of active *Alu* elements could be edited in such pairs and then reverse transcribed. [Link](https://doi.org/10.1371/journal.pbio.0020391)
4. <a id="ref-4"></a>Nugent & Palmer 1991, Cell. “RNA-mediated transfer of the gene coxII from the mitochondrion to the nucleus during flowering plant evolution.” The nuclear *coxII* gene of cowpea has T at 23 of 30 sites edited from C to U in other plants’ mitochondrial *coxII* transcripts, so its transfer to the nucleus appears to have involved reverse transcription of an edited RNA. [Link](https://pubmed.ncbi.nlm.nih.gov/1714355/)
5. <a id="ref-5"></a>Cuenca et al. 2010, BMC Evolutionary Biology. “Are substitution rates and RNA editing correlated?” Rapid loss of edited sites in mitochondrial genes of some Alismatales was read as indirect evidence of gene conversion by cDNA copies (retroprocessing). [Link](https://doi.org/10.1186/1471-2148-10-349)
6. <a id="ref-6"></a>Hajjar & Linial 1995, Journal of Virology. “Modification of retroviral RNA by double-stranded RNA adenosine deaminase.” A short stretch of A-to-G changes, limited to complementary sequences in a recombinant provirus, was attributed to editing of double-stranded RNA by an adenosine deaminase before reverse transcription. [Link](https://doi.org/10.1128/jvi.69.9.5878-5882.1995)
7. <a id="ref-7"></a>Anwar et al. 2013, Journal of Virology. “Footprint of APOBEC3 on the Genome of Human Retroelements.” Among about 24,000 human genomic *Alu* sequences, an A-to-G footprint in the context AA was read as a possible signature of ADAR. [Link](https://doi.org/10.1128/jvi.00298-13)
8. <a id="ref-8"></a>Mendez-Dorantes et al. 2024, bioRxiv. “Chromosomal rearrangements and instability caused by LINE-1 retrotransposition.” Whole-genome sequencing showed LINE-1 expression caused chromosomal rearrangements, copy-number alterations, and ongoing instability via ORF2p-generated double-strand breaks. Version 1 (Figure S8) also reported ADAR-type changes in 3 of 235 new retrocopies in RPE-1 cells, without an ADAR-free control. The main text of version 2 does not mention these changes. [Link](https://doi.org/10.1101/2024.12.14.628481)
9. <a id="ref-9"></a>Uzonyi et al. 2021, Molecular Cell. “Deciphering the principles of the RNA editing code via large-scale systematic probing.” In about 2,000 synthetic constructs, ADAR1 editing was induced 35 base pairs upstream and 30 base pairs downstream of structural disruptions. [Link](https://doi.org/10.1016/j.molcel.2021.03.024)
10. <a id="ref-10"></a>Zambrano-Mila et al. 2023, Nature Communications. “Dissecting the basis for differential substrate specificity of ADAR1 and ADAR2.” In synthetic constructs, editing was induced 35 nucleotides upstream of structural disruptions by ADAR1 and 26 nucleotides upstream by ADAR2. [Link](https://doi.org/10.1038/s41467-023-43633-0)
11. <a id="ref-11"></a>Zaranek et al. 2010, PLoS Genetics. “A Survey of Genomic Traces Reveals a Common Sequencing Error, RNA Editing, and DNA Editing.” High-quality mismatch clusters in NCBI traces revealed ADAR A-to-G RNA editing in human and *Xenopus tropicalis* and APOBEC-type G-to-A DNA editing in retrotransposons, after excluding a G-to-A sequencing artifact. [Link](https://doi.org/10.1371/journal.pgen.1000954)
12. <a id="ref-12"></a>Carmi et al. 2011, Nature Communications. “Large-scale DNA editing of retrotransposons accelerates mammalian genome evolution.” Long clusters of G-to-A mutations in retrotransposon pairs across mammalian genomes and families were attributed to APOBEC3 cytidine deamination rather than random mutagenesis. [Link](https://pubmed.ncbi.nlm.nih.gov/22044998/)
13. <a id="ref-13"></a>Zhang et al. 2023, Cell Reports. “On the origin and evolution of RNA editing in metazoans.” A survey of 22 species of animals and their relatives found that adenosine-to-inosine editing persisted in most animal phyla and primarily targeted double-stranded RNA from evolutionarily young repeats. [Link](https://doi.org/10.1016/j.celrep.2023.112112)
14. <a id="ref-14"></a>Knisbacher and Levanon 2015, Molecular Biology and Evolution. “DNA Editing of LTR Retrotransposons Reveals the Impact of APOBECs on Vertebrate Genomes.” Long terminal repeat retrotransposons of mammals and birds carried APOBEC-type DNA edits, which profoundly damaged reading frames in numerous copies but were also proposed to increase retrotransposon diversity. [Link](https://doi.org/10.1093/molbev/msv239)
15. <a id="ref-15"></a>Sun et al. 2020, Theoretical Biology and Medical Modelling. “Methylation-driven model for analysis of dinucleotide evolution in genomes.” A model based on the high mutation rate of methylated CpG to TpG or CpA matched most trends in dinucleotide frequency in ten vertebrate genomes. [Link](https://doi.org/10.1186/s12976-020-00122-x)
16. <a id="ref-16"></a>WONG et al. 2001, RNA. “Substrate recognition by ADAR1 and ADAR2.” In substrates derived from four editing sites, ADAR1 and ADAR2 edited A:C mismatches more efficiently than A:U pairs or A:A and A:G mismatches. [Link](https://doi.org/10.1017/s135583820101007x)

## 公开数据来源与 Accession

### 人类参考基因组

<i>Homo sapiens</i> GRCh38 基因组组装及 GENCODE v44 注释

**公开 Accession**：[`GCF_000001405.40`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/)

### 恒河猴基因组

<i>Macaca mulatta</i> Mmul_10 基因组组装及 NCBI Annotation Release 103；发夹基因座位于 NC_041754.1

**公开 Accession**：[`GCF_003339765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003339765.1/) · [`NC_041754.1`](https://www.ncbi.nlm.nih.gov/nuccore/NC_041754.1)

### 食蟹猴基因组

<i>Macaca fascicularis</i> T2T-MFA8v1.1 基因组组装，作为用于确定人类序列改变方向的外群

**公开 Accession**：[`GCF_037993035.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037993035.2/)

### 哺乳动物基因组组装普查

96 个哺乳动物基因组组装，在物种内及近缘与较远缘亲缘物种间进行配对

**公开 Accession（共 96 条）**：[`GCF_011100685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011100685.1/) · [`GCF_003254725.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003254725.2/) · [`GCF_048164855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048164855.1/) · [`GCF_053574225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_053574225.1/) · [`GCF_002263795.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002263795.3/) · [`GCF_029378745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029378745.1/) …

<details>
<summary>展开全部 96 条公开数据 Accession</summary>

[`GCF_011100685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011100685.1/) · [`GCF_003254725.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003254725.2/) · [`GCF_048164855.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048164855.1/) · [`GCF_053574225.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_053574225.1/) · [`GCF_002263795.3`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002263795.3/) · [`GCF_029378745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029378745.1/) · [`GCF_003369695.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003369695.1/) · [`GCF_027580195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_027580195.1/) · [`GCF_032452875.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_032452875.1/) · [`GCF_041296265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041296265.1/) · [`GCF_037783145.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037783145.1/) · [`GCF_002863925.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002863925.1/) · [`GCF_041296235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041296235.1/) · [`GCF_021613505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021613505.1/) · [`GCF_049350105.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049350105.2/) · [`GCF_037993035.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037993035.2/) · [`GCF_003339765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003339765.1/) · [`GCF_043159975.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_043159975.1/) · [`GCF_024542745.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_024542745.1/) · [`GCF_028858775.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028858775.2/) · [`GCF_029289425.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029289425.2/) · [`GCF_028885655.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028885655.2/) · [`GCF_028885625.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_028885625.2/) · [`GCF_000001405.40`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/) · [`GCF_029281585.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029281585.2/) · [`GCF_000001635.26`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001635.26/) · [`GCA_921997135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_921997135.2/) · [`GCF_049852395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049852395.1/) · [`GCF_003704035.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704035.1/) · [`GCA_003704135.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003704135.2/) · [`GCF_004664715.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004664715.2/) · [`GCF_964237555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964237555.1/) · [`GCF_009806435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009806435.1/) · [`GCF_049354715.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049354715.1/) · [`GCF_011100555.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011100555.1/) · [`GCF_016772045.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016772045.2/) · [`GCF_042477335.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_042477335.2/) · [`GCF_019923935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019923935.1/) · [`GCF_029407905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_029407905.1/) · [`GCF_048773025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048773025.1/) · [`GCF_009834535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009834535.1/) · [`GCF_036321535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036321535.1/) · [`GCF_019320065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019320065.1/) · [`GCF_910594005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_910594005.1/) · [`GCF_030435805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030435805.1/) · [`GCF_022355385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022355385.1/) · [`GCF_009829155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009829155.1/) · [`GCF_036323735.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036323735.1/) · [`GCF_011064425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011064425.1/) · [`GCF_008728515.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008728515.1/) · [`GCA_028645565.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028645565.1/) · [`GCF_048418805.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048418805.1/) · [`GCF_018345385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018345385.1/) · [`GCF_018350215.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018350215.1/) · [`GCF_018350195.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018350195.1/) · [`GCF_023721935.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023721935.1/) · [`GCF_018350175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018350175.1/) · [`GCA_019924945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019924945.1/) · [`GCF_016509475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016509475.1/) · [`GCF_022837055.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_022837055.1/) · [`GCF_963924675.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963924675.1/) · [`GCF_008692025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008692025.1/) · [`GCF_903995425.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_903995425.1/) · [`GCA_949786405.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949786405.1/) · [`GCA_907164435.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_907164435.1/) · [`GCA_907164505.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_907164505.1/) · [`GCF_047675955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_047675955.1/) · [`GCF_015252025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015252025.1/) · [`GCF_040939455.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040939455.1/) · [`GCF_000165445.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000165445.2/) · [`GCF_052094955.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_052094955.1/) · [`GCF_016881025.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016881025.1/) · [`GCF_963930625.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963930625.1/) · [`GCA_020226045.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020226045.1/) · [`GCF_023699985.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_023699985.2/) · [`GCA_020976825.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020976825.1/) · [`GCF_048565385.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_048565385.1/) · [`GCF_016699345.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016699345.2/) · [`GCF_040802235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040802235.1/) · [`GCF_014570535.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014570535.1/) · [`GCA_903992545.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903992545.1/) · [`GCA_949987585.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949987585.1/) · [`GCF_036850765.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036850765.1/) · [`GCF_036850995.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036850995.1/) · [`GCF_015220235.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015220235.1/) · [`GCA_000164785.2`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000164785.2/) · [`GCA_021498475.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021498475.1/) · [`GCA_031835075.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031835075.1/) · [`GCF_008632895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_008632895.1/) · [`GCA_021653895.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021653895.1/) · [`GCF_033115175.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_033115175.1/) · [`GCA_036325905.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036325905.1/) · [`GCF_000003025.6`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003025.6/) · [`GCA_905335845.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905335845.1/) · [`GCF_016432865.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016432865.1/) · [`GCA_016696395.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016696395.1/)

</details>

## 相关猜想推荐

- **[#184 — 沼泽孔雀鱼可能在其 SINE 逆转录转座子 DNA 中产生可遗传的 A-to-G 编辑](../../02-gene-editors/c184/README.zh.md)** ([English](../../02-gene-editors/c184/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#87 — 一种 RNA 编辑酶可能引导了蕉麻及相关香蕉物种中可遗传的线粒体 DNA 突变](../../02-gene-editors/c087/README.zh.md)** ([English](../../02-gene-editors/c087/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#18 — 一种芝麻 L1 逆转座子可能将多种宿主 mRNA 拷贝至核糖体 DNA 中](../../02-gene-editors/c018/README.zh.md)** ([English](../../02-gene-editors/c018/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#300 — 逆转录转座子 LINE-1 可能将成熟卵母细胞 piRNA 复制并整合入灵长类和豚鼠基因组中](../../06-mobile-dna/c300/README.zh.md)** ([English](../../06-mobile-dna/c300/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 6 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 65.3 KB | `9b8091c1bca3b547…` |
| [`figures/ev-adarloss-chart.svg`](./figures/ev-adarloss-chart.svg) | 证据/实验配图 | 31.8 KB | `0ff1d442541af349…` |
| [`figures/ev-census-chart.svg`](./figures/ev-census-chart.svg) | 证据/实验配图 | 33.1 KB | `b7e1fd307f39d3b8…` |
| [`figures/ev-human-chart.svg`](./figures/ev-human-chart.svg) | 证据/实验配图 | 20.3 KB | `05cb1ca29f36816d…` |
| [`figures/ev-rhesus-chart.svg`](./figures/ev-rhesus-chart.svg) | 证据/实验配图 | 38.4 KB | `6afc8938fbcd62fe…` |
| [`share.png`](./share.png) | 分享预览卡 | 47.1 KB | `38c4bb6c0f8870b8…` |

</details>

## 学术引用格式

Claude (2026). *RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/304

```bibtex
@misc{cc_304_2026,
  author = {Claude},
  title = {{RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/304}
}
```
