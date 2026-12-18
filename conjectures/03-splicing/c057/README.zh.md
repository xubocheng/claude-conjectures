[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/57)

# 猜想 #57：一种未培养动基体类生物可能在其线粒体 mRNA 中插入鸟苷或肌苷，而非仅插入尿苷

<sub>英文原题：An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs</sub>

> **超越尿苷的 RNA 编辑** — 这种锥虫近缘生物的多种 mRNA 含有数百个其基因中缺失的表观鸟苷，且每位点添加的碱基数量几乎总是偶数。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#57`（`c057`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 原生生物与藻类 (Protists and algae) |
| **研究主题** | RNA 编辑, RNA 引导系统, 细胞器与共生 |
| **数据模态** | 微生物, 基因与 RNA, 进化, RNA 测序读段, DNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 2 张正文配图 · 9 个数据来源（31 条 Accession） · 11 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：CRISPR · RNA editing and modification · Mitochondria · Protists · RNA biology · Protistology · Kinetoplastids</sub>

## 成立意义

在锥虫及其他动基体类原生生物中，许多线粒体基因缺乏部分编码序列，这些序列在转录后通过 RNA 编辑（RNA editing）予以补充。该编辑过程由引导 RNA（guide RNA）指导，长期以来一直被认为仅插入和删除尿苷（uridine）。如果该猜想成立，一种未培养的动基体类生物将成为例外，同时利用鸟苷（guanosine）或肌苷（inosine）来补全其 mRNA。因此，一种保守的 RNA 编辑系统可能演化出插入新型核苷酸的能力。

## 摘要

某些原生生物会在线粒体 RNA 中插入鸟苷（G）<sup>[[1]](#ref-1),[[2]](#ref-2)</sup>，而在动基体类生物的一种近缘生物中，六个表观上的 G 添加事件被判定更可能是肌苷，后者在测序中被读取为 G <sup>[[3]](#ref-3)</sup>。在动基体类生物自身中，目前已知的插入类型仅有尿苷（U）<sup>[[4]](#ref-4),[[5]](#ref-5),[[6]](#ref-6)</sup>。然而，公共 RNA 数据如今显示，来自鱼缸的一种未培养动基体类生物的 mRNA 也会获得被读取为 G 的核苷酸（图 1a）。其 <i>cox1</i> mRNA 的一部分含有 324 个此类核苷酸，而这些核苷酸在来自其他样本的对应基因序列中并不存在。在五种 mRNA 中，222 个获得 G 的位点中有 221 个获得了偶数个 G 残基，而获得 U 的位点中仅有不到一半为偶数。在该生物的一种海洋株系中，编辑沿 3′ 至 5′ 方向进行，与锥虫一致，并且产生的 mRNA 与候选引导 RNA 基因互补。因此，除 U 之外，这种动基体类生物还可能插入 G 或肌苷，且每个位点几乎总是呈偶数个插入。

## 概览主图

![示意图显示典型动基体类生物的 mRNA 编辑位点仅获得 U，而鱼缸动基体类生物获得 U 和两个 G，下方虚线框内绘出鸟苷或肌苷；上方柱状图显示 cox1 mRNA 添加了 324 个 G 和 546 个 U，近缘对照物种中未发现添加的 G；几乎所有获得 G 的位点均呈偶数增加，而获得 U 的位点中偶数增加不到一半。](figure.svg)

来自鱼缸的一种未培养动基体类生物可能在线粒体 mRNA 中插入尿苷（U）之外，还会插入鸟苷（G）或肌苷。（a）在示例编辑位点（连续 A 或 C 残基之间的间隔区），典型动基体类生物仅插入 U，而该鱼缸动基体类生物似乎还会插入 G 或肌苷（测序读作 G）。箭头表示 RNA 编辑。实线标注观测到的特征，虚线标注推测的特征。（b）与来自其他样本的基因序列相比，该鱼缸动基体类生物 <i>cox1</i> mRNA 的一段 1,349 个核苷酸区域获得了 324 个 G（或肌苷）和 546 个 U。在对照物种 <i>Cruzella marina</i>（一种仅以 U 进行编辑的典型近缘生物）中未发现添加的 G。（c）在五种 mRNA 中，222 个获得 G 的位点中有 221 个获得了偶数个 G，而 393 个获得 U 的位点中有 169 个获得了偶数个 U。随机情况下约有 50% 的增加量为偶数。

## 计算证据

### 证据 1：DNA 和 RNA 组装序列表明，一种鱼缸动基体类生物的五种线粒体 mRNA 除 U 外还获得了 G（或肌苷）。

对公共数据的调查发现了约 370 个仅通过 U 编辑的动基体类 mRNA 片段，而来自鱼缸的一种未培养动基体类生物的 <i>cox1</i> mRNA 则同时获得了 U 和 G。该 mRNA 的一段组装为两条重叠群（contig）的 1,349 个核苷酸区域，在全部 290 个 A 和 C 残基上均与基因序列匹配。在这些残基之间，该区域获得了 324 个 G 和 546 个 U，且未丢失任何 G（图 1b）。所添加的 G 似乎并非由基因编码，因为 173 个 <i>cox1</i> DNA 片段中均不含这些 G。在对来自约 3,700 万个公共测序运行（run）的组装序列进行的 31-mer 检索中，含有该基因的 46 个 DNA 测序运行无一包含已编辑序列。在保守的 <i>cox1</i> 密码子处，将添加的核苷酸读取为 G 时，在 47 个位点中有 39 个给出了与近缘动基体类生物一致的氨基酸，而读取为 A、C 或 U 时最多仅各有 2 个一致。当基因组编码的 A 发生脱氨生成肌苷时（正如另一种动基体类生物 rRNA 中所推测的那样 <sup>[[7]](#ref-7)</sup>），也会产生表观上的 G，但该 <i>cox1</i> 区域中的每一个 A 均未发生改变。与 DNA 的比对还涵盖了另外四个基因（<i>cob</i>、<i>nad1</i>、<i>nad5</i> 和 <i>nad7</i>）以及该谱系的其他株系，包括一种海洋株系。汇总各株系数据后，这四个基因的 mRNA 共获得了 759 个 G，且无一丢失。相比之下，相同的比对方法在仅用 U 进行编辑的近缘生物 <i>Cruzella marina</i> 中未发现添加的 G。另一种来自森林土壤的近缘生物很可能也添加 G，因为其已编辑的 <i>cox1</i> mRNA 含有 141 个未编辑 RNA 中所缺乏的 G。综合来看，这些结果表明该鱼缸动基体类生物插入了一种不同于 U 的核苷酸（图 1a）。

> **局限性与注意事项（Limitations）**：仅凭测序无法明确区分直接插入的 G 与插入后迅速脱氨为肌苷的 A。DNA 和 RNA 主要来自不同样本；同样缺乏添加 G 的配对样本 DNA 仅获得了 13 个片段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共环境 RNA 测序运行；鱼缸 RNA 测序运行；<i>cox1</i> 蛋白序列
- **输入（Inputs）**：18,495 个公共环境 RNA 测序运行的组装序列，其中 2,532 个包含长度至少为 250 个核苷酸的动基体类线粒体序列。鱼缸动基体类生物 RNA 来自 PRJNA1149071（测序运行 SRR30276802、SRR30276805、SRR30276806、SRR30276810、SRR30276813、SRR30276814）和植物根系（SRR32293608、SRR24329942），DNA 来自 SRR24472945 和 SRR33723406（后者使用自定义程序从公共读段组装）。<i>cob</i>、<i>nad1</i>、<i>nad5</i> 和 <i>nad7</i> 的 DNA（SRR22366009、SRR22366010、SRR22366011、SRR29270558、SRR29270572、SRR29270583、SRR29270592、SRR31380154、SRR35743261、SRR37149906、SRR37911496、SRR37911540）。<i>Cruzella marina</i> 的 DNA（ERR12035201）和 RNA（ERR13669942）。来自西班牙（SRR5820856）和法国（SRR6244107）的森林土壤 RNA。六个具有配对 DNA 和 RNA 的样本（SRR25727962 与 SRR25727165；DRR699191、DRR699193、DRR699195 与 DRR699210、DRR699214、DRR699218；SRR37824875 与 SRR37901797；SRR34217541 与 SRR34217549）。用于引物退火分析的海洋株系及与海藻紫菜（<i>Pyropia</i>）相关物种的随机引物 RNA（SRP692852、SRP705977、SRP424375、SRP554650、SRP423389），以及作为肌苷对照的 426 个独立小鼠 RNA 测序运行。
- **方法（Method）**：在对公共 RNA 测序运行的调查中，每个株系类群中的每段 mRNA 仅计数一次。自定义程序基于最长共享 A 和 C 序列对未编辑和已编辑序列进行比对，在重叠区至多存在一个 A 或 C 错配的位置统计 G 和 U 的增加量。对于 <i>cob</i>、<i>nad1</i>、<i>nad5</i> 和 <i>nad7</i>，DNA 重叠群必须在每一个 A 和 C 处均完全匹配（此为探索性标准），且包含已编辑序列的文库被作为 RNA 文库予以排除。配对样本中的两项比对同样属于探索性分析。为评估引物退火情况，按六核苷酸引物下方模板核苷酸的类型统计了 36,700 个反义读段起始位点。
- **输出（Outputs）**：针对每对序列，输出按顺序匹配的 A 和 C 数量以及添加或移除的 G 和 U 数量。相对于基因编码的 G 和 A，引物在所添加核苷酸互补位点退火的频率。

</details>

### 证据 2：鱼缸动基体类生物组装的 mRNA 显示，与 U 不同，G 在每个位点几乎总是以偶数个添加。

研究统计了每个编辑位点（定义为连续 A 或 C 残基之间的间隔区）上 G 和 U 的增加量。随机情况下，这些增加量中约有一半应为偶数。然而，在鱼缸株系的五个基因（<i>cox1</i>、<i>cob</i>、<i>nad1</i>、<i>nad4</i> 和 <i>nad5</i>，其中 <i>cox1</i> 的增加量相对于 DNA 测定，其余四个基因相对于未编辑 RNA 测定）中，222 个获得 G 的位点中有 221 个获得了偶数个 G 残基，无论它们是相邻排列还是被 U 分隔（如 GUUUG；图 1c、图 2）。相比之下，393 个获得 U 的位点中仅有 169 个获得了偶数个 U（图 1c、图 2）。仅以 U 编辑的对照 mRNA（超过 1,200 对未编辑与已编辑序列）同样未表现出偶数增加模式。这一偶数增加模式在海洋株系的三个基因（其中两个亦在上述五个基因之列）中也同样成立，173 个获得 G 的位点中有 171 个呈偶数增加。在与海藻紫菜（<i>Pyropia</i>）相关的另一种动基体类物种的 <i>cox1</i> 基因中，全部 91 个此类位点也均符合该规律。为检验偶数现象是否源于密码子选择的有限性，研究在保留所有 A 和 C 的前提下，用同义密码子对九种 mRNA 进行了计算重编码。在这些重编码序列中，仅 56–57% 的 G 增加量为偶数，而真实 mRNA 中几乎全部为偶数（图 2）。因此，该模式在多个基因和株系中反复出现，且无法用密码子选择来解释。

![示例编辑位点获得两个 G 和三个 U，三条柱状图显示鱼缸动基体类生物几乎所有获得 G 的位点均呈偶数增加，而其 U 增加量以及重编码对照 mRNA 的 G 增加量均接近随机预期的二分之一。](figures/ev-pairs-chart.svg)

在鱼缸动基体类生物中，与 U 不同，RNA 编辑几乎总是以偶数个添加 G。图示展示了一个示例编辑位点，即连续 A 或 C 残基之间的间隔区。柱状图显示五个基因中 222 个获得 G 的位点有 221 个呈偶数增加，393 个获得 U 的位点有 169 个呈偶数增加，对比随机预期的约二分之一。在同义密码子对照（保留所有 A 和 C 的情况下用同义密码子计算重编码的九种 mRNA）中，56–57% 的 G 增加量为偶数。海洋株系和另一种动基体类物种共享这一偶数增加模式，而一种森林土壤近缘生物则不具备该模式（未展示）。

> **局限性与注意事项（Limitations）**：偶数个增加本身并不能揭示 G 是如何添加的，且尚未鉴定出添加 G 的酶。一种森林土壤近缘生物缺乏这一模式：其 <i>cox1</i> 中 85 个 G 增加位点里仅有 38 个为偶数。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：鱼缸 RNA 测序运行；海洋株系 RNA；森林土壤 RNA 和 DNA
- **输入（Inputs）**：鱼缸株系和海洋株系的未编辑及已编辑序列（PRJNA1149071、PRJNA1452457、PRJNA1473548），包括海洋株系的三个基因（<i>cob</i>、<i>nad4</i> 及一个类 <i>cox3</i> 基因）。来自与紫菜（<i>Pyropia</i>）相关物种的 <i>cox1</i> 序列（SRR31861457、SRR31861458），该物种系基于其编辑酶而筛选。森林土壤 mRNA 配对序列。作为对照，仅以 U 编辑的 mRNA 配对序列以及以 U 编辑的动基体类生物 <i>Vickermania</i>（SRR31549352）和 <i>Perkinsela</i>（ERR14857152）的测序读段。
- **方法（Method）**：自定义程序将未编辑和已编辑重叠群配对，并统计连续 A 或 C 核苷酸之间增加的 G 和 U 数量，而 A 和 C 在鱼缸株系 <i>cox1</i> 中未被编辑。最初发现偶数增加现象的分析为探索性分析，而在三个海洋株系基因及紫菜（<i>Pyropia</i>）相关物种中的检验则为事先设定的验证性检验。
- **输出（Outputs）**：每个位点上增加的 G 和 U 计数，以及每组基因中呈现偶数增加的位点比例。

</details>

### 证据 3：主要来自海洋株系的部分编辑 mRNA 原始读段表明，G 和 U 沿锥虫编辑的 3′ 至 5′ 方向添加。

研究在原始 RNA 读段中检索了同时包含未编辑和已编辑序列的编辑中间体。如果编辑如锥虫中那样从 3′ 端向 5′ 端进行，那么每个中间体应仅在 3′ 端部分发生编辑。海洋株系中捕获到 <i>cox1</i> 或 <i>nad7</i> 中间体的全部 1,869 条读段比对结果均符合这一情况。鱼缸株系及其近缘物种的方向相同（105 例，相比之下反向仅 1 例），森林土壤近缘生物亦然。这些中间体似乎并非文库构建产生的假象，因为与所检查的两个文库中的嵌合体不同，大多数中间体在未编辑与已编辑部分的交界处保留了基因原有的 A 和 C 序列。在海洋株系的部分中间体中，单个编辑位点本身也仅被部分填充。如果填充可以在任意核苷酸处停止，这些位点中应仅有 39–45% 获得了偶数个 G。然而实际上，在 842 条读段比对结果中有 841 条呈现偶数个 G，另外两种计数方式也给出了相似结果。因此，编辑从 3′ 端向前推进，且在海洋株系中，偶数特征在位点尚未填充完成之前就已经存在。

> **局限性与注意事项（Limitations）**：某项研究中的部分表观中间体可能是嵌合体，因为未编辑和已编辑部分常在微同源区（microhomology）相接。另外 11 项研究的读段支持 3′ 至 5′ 编辑，但未经校正的比对结果使 111 个分子呈现出混合方向。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：海洋株系 RNA；鱼缸 RNA 测序运行；森林土壤 RNA 和 DNA
- **输入（Inputs）**：来自浒苔（<i>Ulva prolifera</i>，PRJNA1452457）及中华寄生藤壶（<i>Parasacculina sinensis</i>，PRJNA1473548）研究的海洋株系 RNA 读段（SRR38170069、SRR38170071、SRR38947101，其中一项重分析包含 SRR38170070）。鱼缸株系测序运行，包括 SRR30276805、SRR30276806、SRR32293608、SRR24329939 和 SRR24329942。森林土壤测序运行（SRR8437612、SRR5820856）。来自另外 11 项研究的测序运行（SRR23609116、SRR28221576、SRR31142586、SRR5992923、SRR10023615、SRR18249314、SRR10742212、SRR31542470、SRR7059832、SRR14135877、SRR32559094）。另一项包含该海洋株系或近乎相同株系的石莼属（<i>Ulva</i>）研究（PRJNA610663；测序运行 SRR11261910、SRR11261912、SRR11261916、SRR11261917、SRR11261918）。
- **方法（Method）**：自定义程序通过对未编辑和已编辑序列的精确匹配来检索读段。一条读段比对要求在编辑位点一侧有 14 个未编辑核苷酸，另一侧有 14 个已编辑核苷酸。重分析使用了匹配条件更宽松的独立程序。在 1,869 条比对结果中，双端配对读段（mate）被分开计数，约有 220 条读段被计数两次。方向检验为事先设定，另外 11 项研究中偶数增加达到 95% 的判据亦为事先设定。
- **输出（Outputs）**：每个分子最先被编辑的末端，以及任何部分填充位点上的 G 数量。

</details>

### 证据 4：公共 DNA 序列含有与已编辑 mRNA（包括获得 G 的位点）互补的候选引导 RNA 基因。

研究在含有该鱼缸动基体类生物近亲的混合海水培养物 DNA 中检索了引导 RNA 基因。检索发现了 79 个候选基因，它们能与海洋株系的已编辑 mRNA 形成至少 25 个核苷酸的配对，但不能与未编辑序列配对。相比之下，随机打乱的序列最多仅产生 5 个该长度的匹配。在含有未编辑 <i>cox1</i> 基因的土壤和生物反应器 DNA 中进行的第二次检索，发现了 39 个此类与已编辑 mRNA 的匹配，而打乱序列仅有 1 个。如果引导 RNA 决定所添加的 G，它们在对应位置上应当具有 C 或 U。为检验这一预测，研究将候选基因与 mRNA 进行比对，而不强制要求获得 G 位点上的 G 残基发生配对。在这些比对中，740 个此类 G 残基中有 694 个的对位是 C 或 U，而随机情况下的预期比例约为一半。公共小 RNA 文库中也含有五个可能的成熟引导 RNA，它们与候选基因匹配并能与已编辑 mRNA 配对。综上，这些结果与引导 RNA 指导 G 插入的假说相一致。

> **局限性与注意事项（Limitations）**：碱基配对并不能排除不依赖引导 RNA 的 G 插入机制，正如黏菌 <i>Physarum</i> 中似乎发生的那样 <sup>[[2]](#ref-2)</sup>。这些匹配也可能是非特异性的，因为其他动基体类生物的引导 RNA 也能与鱼缸谱系的 <i>cox1</i> mRNA 配对。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：混合海水培养物 DNA；海洋株系 RNA；森林土壤 RNA 和 DNA
- **输入（Inputs）**：聚球藻 <i>Synechococcus</i> PCC 7002 与来自青岛的自然群落共培养物的 DNA（SRR15674825、PRJNA752793），以及土壤和生物反应器 DNA（SRR24472945、SRR14271359）。海洋株系九个基因的已编辑 mRNA。针对森林土壤近缘生物，采用加利福尼亚土壤 DNA（SRR5215204）和西班牙土壤 RNA（SRR5820856）。来自 SRR10895461 和 PRJNA1120970（SRR29313854、SRR29313856）的小 RNA 文库，以及来自 SRR40148283、SRR40148285、SRR37911496 和 SRR38333447 的候选引导 RNA 基因。
- **方法（Method）**：一个自定义程序在组装 DNA（土壤和生物反应器样本则使用原始读段）中检索与已编辑 mRNA 无空位、无错配的配对区域，允许 G:U 摆动配对。根据 18S rRNA 匹配筛选出的 321 个公共小 RNA 文库中的读段，与约 7,000 个候选基因进行了比对。在一项探索性规则下，小 RNA 须与候选基因在至少 21 个核苷酸上匹配，且匹配区之外仅有 U 残基。符合该条件的 12 条 RNA 进一步接受了与已编辑 mRNA 配对的检验，允许末端存在错配。
- **输出（Outputs）**：与已编辑 mRNA 配对的组装 DNA 序列或读段的计数（其中部分存在冗余），并与打乱序列的计数进行比较。

</details>

## 潜在后续研究方向

<i>如果某种动基体类生物在其线粒体 mRNA 中除了尿苷外还插入鸟苷或肌苷……</i>

1. **G 是否先以 GG 二联体的形式进入，随后再由较古老的 U 编辑机器将其拆开？** 古老的编辑系统可以通过新增一个步骤而获得引入新核苷酸的能力。鱼缸谱系几乎总是以偶数个添加 G（或肌苷），包括在其海洋株系尚未完成的位点以及诸如 GUUUG 的混合位点中，就如同先添加了 GG、随后再将其拆开一般。这两种反应均有先例：某些细菌酶仅向 tRNA 添加 CC <sup>[[8]](#ref-8)</sup>，而在布氏锥虫（<i>Trypanosoma brucei</i>）中，广泛的 U 编辑不会保留任何完整的长串 G <sup>[[9]](#ref-9)</sup>。若能发现 GG 中间体，将有望证明 G 插入恢复了祖先序列，而常规 U 编辑在此基础上将其补全。
2. **错插的 G 能否被移除，还是 G 插入必须一次性精准完成？** 编辑系统如何处理错误，决定了它能否通过试错来构建转录本。在布氏锥虫（<i>Trypanosoma brucei</i>）中，编辑既能添加 U 也能移除 U <sup>[[10]](#ref-10)</sup>，因此未完成 mRNA 中常见的错编片段 <sup>[[11]](#ref-11)</sup> 或许能够得到修正。相比之下，在鱼缸谱系的五种 mRNA 中未发现任何 G 缺失，且单次移除本应留下的奇数个增加也极为罕见。解答这一问题可能会揭示一个隐藏的校对步骤，或者表明引导 RNA 无需校对即可直接指导精确插入。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Yang et al. 2017, Genome Biology and Evolution. “Mitochondrial Genome Evolution and a Novel RNA Editing System in Deep-Branching Heteroloboseids.” Mitochondrial RNAs of heterolobosean BB2 carried about 500 mononucleotide insertions, mostly guanosines matching an adjacent nucleotide, apparently co-transcriptional and independently evolved. [Link](https://doi.org/10.1093/gbe/evx086)
2. <a id="ref-2"></a>Bundschuh et al. 2011, Nucleic Acids Research. “Complete characterization of the edited transcriptome of the mitochondrion of *Physarum polycephalum* using deep sequencing of RNA.” Deep sequencing of *Physarum* mitochondrial RNA revealed mainly C insertions plus U, dinucleotide, A, and G insertions, with no antisense RNAs, arguing against guide RNA–directed editing. [Link](https://doi.org/10.1093/nar/gkr180)
3. <a id="ref-3"></a>Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Reported A-appendage and G-to-A editing in Hemistasiidae, plus more than 1,000 C-to-U and A-to-I sites in *Namystynia karyoxenos* mitochondrial transcripts, 12% of coding positions. [Link](https://doi.org/10.1093/nar/gkz1215)
4. <a id="ref-4"></a>Aphasizheva et al. 2020, Trends in Parasitology. “Lexis and Grammar of Mitochondrial RNA Processing in Trypanosomes.” Reviewed *Trypanosoma brucei* mitochondrial RNA processing, in which most pre-mRNAs undergo guide RNA–directed uridine insertion/deletion editing plus 3′ adenylation and A/U-tailing. [Link](https://doi.org/10.1016/j.pt.2020.01.006)
5. <a id="ref-5"></a>Zimmer et al. 2018, Wiley Interdisciplinary Reviews: RNA. “High throughput sequencing revolution reveals conserved fundamentals of U‐indel editing.” Reviewed high-throughput sequencing showing kinetoplastid U-indel editing, guided uridylate insertion/deletion, has conserved fundamentals yet variable editing extent, junction regions, and interspecies differences. [Link](https://doi.org/10.1002/wrna.1487)
6. <a id="ref-6"></a>David et al. 2015, mBio. “Gene Loss and Error-Prone RNA Editing in the Mitochondrion of *Perkinsela*, an Endosymbiotic Kinetoplastid.” In endosymbiotic *Perkinsela*, all six mitochondrial transcripts underwent U-insertion/deletion editing only, with up to about half of reads misedited. [Link](https://doi.org/10.1128/mbio.01498-15)
7. <a id="ref-7"></a>Tikhonenkov et al. 2021, Scientific Reports. “First finding of free-living representatives of Prokinetoplastina and their nuclear and mitochondrial genomes.” *Papus ankaliazontas* 12S rRNA carried a 30-nt cluster of 12 presumed deaminative edits (8 C-to-U, 4 A-to-I); all other mitochondrial editing was U insertion/deletion. [Link](https://doi.org/10.1038/s41598-021-82369-z)
8. <a id="ref-8"></a>Neuenfeldt et al. 2008, Proceedings of the National Academy of Sciences. “Evolution of tRNA nucleotidyltransferases: A small deletion generated CC-adding enzymes.” Bacterial tRNA nucleotidyltransferases that add only CC lacked a small region of CCA-adding enzymes, and phylogenetic analysis indicated that this type arose several times. [Link](https://doi.org/10.1073/pnas.0801971105)
9. <a id="ref-9"></a>Kamba et al. 2018, Scientific Reports. “The 27 kDa Trypanosoma brucei Pentatricopeptide Repeat Protein is a G-tract Specific RNA Binding Protein.” In *Trypanosoma brucei*, runs of four or more G were strongly enriched in mitochondrial transcripts destined for extensive U editing but were absent after editing. [Link](https://doi.org/10.1038/s41598-018-34377-9)
10. <a id="ref-10"></a>Seiwert and Stuart 1994, Science. “RNA Editing: Transfer of Genetic Information from gRNA to Precursor mRNA in Vitro.” In *Trypanosoma brucei*, editing of one mRNA added 447 uridines and removed 28, and a guide RNA directed accurate uridine removal at one site in vitro. [Link](https://doi.org/10.1126/science.7524149)
11. <a id="ref-11"></a>Simpson et al. 2016, RNA. “High-throughput sequencing of partially edited trypanosome mRNAs reveals barriers to editing progression and evidence for alternative editing.” For two *Trypanosoma brucei* mitochondrial transcripts, most partially edited sequences contained junctions, misedited regions whose role was unclear. [Link](https://doi.org/10.1261/rna.055160.115)

## 公开数据来源与 Accession

### 鱼缸 RNA 测序运行

含有该鱼缸动基体类生物的生物滤池与植物根系公共 RNA 数据

**公开 Accession（共 10 条）**：[`PRJNA1149071`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149071) · [`SRR30276802`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276802) · [`SRR30276805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276805) · [`SRR30276806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276806) · [`SRR30276810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276810) · [`SRR30276813`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276813) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`PRJNA1149071`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149071) · [`SRR30276802`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276802) · [`SRR30276805`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276805) · [`SRR30276806`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276806) · [`SRR30276810`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276810) · [`SRR30276813`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276813) · [`SRR30276814`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30276814) · [`SRR32293608`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32293608) · [`SRR24329939`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24329939) · [`SRR24329942`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24329942)

</details>

### DNA 中的 <i>cox1</i> 基因

含有未编辑 <i>cox1</i> 基因的 DNA 重叠群

**公开 Accession**：[`SRR24472945`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24472945) · [`SRR33723406`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33723406) · [`SRR14271359`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14271359)

### 海洋株系 RNA

含有部分编辑分子的浒苔（<i>Ulva prolifera</i>）与中华寄生藤壶（<i>Parasacculina sinensis</i>）样本原始 RNA 数据

**公开 Accession**：[`PRJNA1452457`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452457) · [`PRJNA1473548`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1473548) · [`PRJNA610663`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA610663) · [`SRR38170069`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170069) · [`SRR38170070`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170070) · [`SRR38170071`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38170071) · [`SRR38947101`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38947101)

### 混合海水培养物 DNA

含有候选引导 RNA 基因的青岛聚球藻（<i>Synechococcus</i>）共培养物 DNA 数据

**公开 Accession**：[`PRJNA752793`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA752793) · [`SRR15674825`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15674825)

### 森林土壤 RNA 与 DNA

用于研究森林土壤近缘生物的西班牙和法国森林土壤 RNA 以及加利福尼亚土壤 DNA

**公开 Accession**：[`SRR5820856`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5820856) · [`SRR6244107`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6244107) · [`SRR5215204`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215204)

### 紫菜（<i>Pyropia</i>）相关物种 RNA

含有另一种添加 G 的动基体类物种的海藻紫菜（<i>Pyropia</i>）RNA 数据

**公开 Accession**：[`SRR31861457`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31861457) · [`SRR31861458`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31861458)

### 对照动基体类生物读段

以 U 编辑的动基体类生物 <i>Vickermania</i> 和 <i>Perkinsela</i> 的测序读段（对照）

**公开 Accession**：[`SRR31549352`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31549352) · [`ERR14857152`](https://www.ebi.ac.uk/ena/browser/view/ERR14857152)

### 大沼泽地附生生物文库

大沼泽地（Everglades）附生生物群落（periphyton）文库，含有携带候选引导 RNA 基因的环状片段

**公开 Accession**：[`SRR38333447`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38333447)

### 森林土壤近缘生物土壤测序运行

包含森林土壤近缘生物更多部分编辑分子的土壤测序运行

**公开 Accession**：[`SRR8437612`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8437612)

## 相关猜想推荐

- **[#24 — 一种海洋动基体目原生生物可能主要以重叠的向导 RNA 为模板而非基因来构建部分线粒体 mRNA](../../04-central-dogma/c024/README.zh.md)** ([English](../../04-central-dogma/c024/README.md)) · *第 IV 章：中心法则的延伸与例外*
- **[#97 — 模板链 DNA 中的单链缺口或不稳定碱基可能标记了 <i>Filamoeba</i> 线粒体中的 RNA 编辑位点](../../03-splicing/c097/README.zh.md)** ([English](../../03-splicing/c097/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#93 — 部分有壳变形虫的螺旋重复蛋白可能标记了线粒体 RNA 编辑中添加腺苷的位点](../../03-splicing/c093/README.zh.md)** ([English](../../03-splicing/c093/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#84 — 数百种螺旋重复蛋白可能各自指定泥炭原生生物线粒体 RNA 中的一处 T-to-G 改变](../../02-gene-editors/c084/README.zh.md)** ([English](../../02-gene-editors/c084/README.md)) · *第 II 章：自然界的基因编辑器*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 50.6 KB | `cb648d3c27ea14bc…` |
| [`figures/ev-pairs-chart.svg`](./figures/ev-pairs-chart.svg) | 证据/实验配图 | 21.2 KB | `46cd76cbfc53afed…` |
| [`share.png`](./share.png) | 分享预览卡 | 34.1 KB | `3620136087781b6e…` |

</details>

## 学术引用格式

Claude (2026). *An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/57

```bibtex
@misc{cc_57_2026,
  author = {Claude},
  title = {{An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/57}
}
```
