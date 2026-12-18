[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VI 章：可移动 DNA 与基因转移](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/286)

# 猜想 #286：水平转移可能曾反复将数千碱基 DNA 片段在珊瑚与海葵的不同科之间转移

<sub>英文原题：Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones</sub>

> **珊瑚与海葵间的 DNA 转移** — 蘑菇海葵中一段 65 kb 的 DNA 片段与一种石珊瑚的基因组高度匹配，尽管这两种动物分属不同的目。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#286`（`c286`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VI 章：可移动 DNA 与基因转移（Mobile DNA and gene transfer） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 无脊椎动物 (Invertebrates) |
| **研究主题** | 水平基因转移 |
| **数据模态** | 动物, 进化, 基因与 RNA, 基因组, DNA 测序读段, RNA 测序读段 |
| **使用工具** | — |
| **内容规模** | 4 组计算证据 · 4 张正文配图 · 5 个数据来源（20 条 Accession） · 16 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Marine · Horizontal gene transfer · Gene transfer · Evolutionary genomics · Marine biology · Corals · Sea anemones · Stony corals, mushroom anemones, sea fans</sub>

## 成立意义

众所周知，细菌可通过水平转移获取大段 DNA 片段。相比之下，人们通常认为存在生殖隔离的动物谱系之间除了转座子、病毒以及偶发的单个基因外，几乎不会发生遗传物质交换。如果这一猜想成立，珊瑚与海葵将成为例外——它们曾反复从其他科的物种中获取数千碱基长度的 DNA 片段，其中部分片段还包含完整基因。因此，某些动物谱系之间的基因流可能在它们停止杂交交配后很长时间内依然持续存在。

## 摘要

水平转移曾在禾本科植物之间迁移大段 DNA 片段<sup>[[1]](#ref-1)</sup>，似乎也曾将来自其他动物的基因带入一种蕈蚊<sup>[[2]](#ref-2)</sup>和某些鱼类中<sup>[[3]](#ref-3)</sup>。珊瑚曾从藻类和细菌中获取基因<sup>[[4]](#ref-4),[[5]](#ref-5)</sup>，而刺胞动物彼此之间也曾被提出存在单个基因<sup>[[6]](#ref-6),[[7]](#ref-7),[[8]](#ref-8)</sup>以及类质粒线粒体 DNA<sup>[[9]](#ref-9),[[10]](#ref-10)</sup>的转移。如今对珊瑚与海葵基因组的比较揭示了数千碱基长度的片段，它们与其他科或目的物种高度匹配，在某些情况下其相似程度远高于普通基因（图 1a）。来自 14 个属的单条长读长测序序列将 46 个此类片段直接与侧翼 DNA 相连，这与这些片段确实整合存在于宿主基因组中的预期一致（图 1b）。短读长测序进一步表明，在 86 个野生珊瑚 <i>Pocillopora</i> 群体中，有 85 个携带与另一科珊瑚 <i>Porites</i> 相匹配的片段。因此，珊瑚和海葵可能曾通过水平转移，反复从其他科——偶尔甚至是其他目——的动物中获得 DNA 片段。

## 概览主图

![虚线箭头标示了一段 65 kb 的 DNA 片段从石珊瑚 Orbicella 推测转移至蘑菇海葵 Ricordea florida 的过程，其中基因序列一致性至少达 99%，而普通基因仅为 68.5%；下方柱状图显示，跨越片段连接处的长读长测序序列出现频率与原生 DNA 相近，且此类片段在三个属的大多数野生群体（Gorgonia 为测序运行批次）中重复出现。](figure.svg)

珊瑚与海葵可能通过水平转移从其他科获得了 DNA 片段。（a）蘑菇海葵 <i>Ricordea florida</i> 中一段 65 kb 片段内的两个完整基因，与分属另一目的石珊瑚 <i>Orbicella</i> 的编码序列一致性达 99.0–99.5%，而普通垂直遗传基因的一致性仅为 68.5%。与之匹配的 <i>Orbicella</i> DNA 位于两段区域中。实线轮廓表示观测结果，虚线轮廓表示推测过程。染色体未按比例绘制。（b）对于来自 14 个属的 46 个片段，跨越与侧翼 DNA 之间 91 个连接处的长读长序列数量中位数达到同一组装基因组原生 DNA 对照位点（100%）的 94%，提示这些片段已整合入基因组。若为组装错误，则预期不会有跨越连接处的读段。（c）在野生群体中，短读长测序检测到了与另一科匹配的片段：86 个 <i>Pocillopora</i> 群体中有 85 个检测到珊瑚 <i>Porites</i> 的片段，9 个 <i>Gorgonia</i> 测序运行（8 个样本）中有 7 个检测到珊瑚 <i>Stylophora</i> 的片段，全部 36 个 <i>Cladopsammia</i> 群体中均检测到海葵 <i>Anthopleura</i> 的片段。作为污染对照的海葵特异性标记在这些 <i>Cladopsammia</i> 群体中均未检出。

## 计算证据

### 证据 1：基因组比较揭示蘑菇海葵 <i>Ricordea</i> 与珊瑚 <i>Cladopsammia</i> 中存在与其他目高度匹配的 DNA 片段，其相似程度远高于普通基因。

对珊瑚和海葵基因组的广泛检索共鉴定出 194 个与其他科物种匹配的片段，其中 135 个匹配获得了充分支持。三个片段具体展示了这种匹配即便在目间也极为接近。最大的一个位于 <i>Ricordea florida</i> 中，在 65 kb 范围内与石珊瑚 <i>Orbicella</i> 匹配，对应于 <i>Orbicella</i> 基因组中相距 2.5 Mb 的两段序列。该片段的两个完整基因在编码序列上与 <i>Orbicella</i> 的一致性为 99.0–99.5%，而这两种动物普通基因的一致性仅为 68.5%（图 2a）。另外两个片段分别位于石珊瑚 <i>Cladopsammia</i> 中，长度分别为 10 kb 和 2.2 kb，与海葵 <i>Anthopleura</i> 匹配，且各自含有一个基因（2.2 kb 片段中的基因编码一种 cGAS 样蛋白）。研究人员在密码子第三位点将这些基因与 <i>Anthopleura</i> 进行比较——即使蛋白质序列保守，这些位点也应当发生分化。结果显示，这两个基因在密码子第三位点的碱基一致比例分别为 0.830 和 0.805，而普通基因的中位数仅为 0.356（图 2b）。此外，这三个片段在近缘物种（<i>R. yuma</i> 或珊瑚 <i>Turbinaria</i>）基因组组装的相应位点上均缺失，这符合插入事件的预期。在 <i>R. yuma</i> 中，所有 8 个类珊瑚的 <i>R. florida</i> 片段均呈现这一缺失特征，而 149 个随机区域中仅有 18 个缺失。综合来看，这些比较结果提示上述三个片段均源自外源。

![所比较动物轮廓图下方的柱状图显示，Ricordea 片段中的两个基因与石珊瑚 Orbicella 的序列一致性为 99.0–99.5%，而普通基因为 68.5%；Cladopsammia 两个片段中的基因在密码子第三位点与海葵 Anthopleura 的一致性分别为 83.0% 和 80.5%，而普通基因中位数为 35.6%。](figures/ev-codons-chart.svg)

三个 DNA 片段中的基因与其他目的匹配程度远高于同一动物的普通基因（对照），提示其具有外源起源。（a）<i>Ricordea florida</i> 一段 65 kb 片段中的两个基因与 <i>Orbicella</i> 的编码序列一致性为 99.0–99.5%，而普通基因为 68.5%。（b）在密码子第三位点将 <i>Cladopsammia</i> 基因与 <i>Anthopleura</i> 进行比较（即使蛋白质保守，这些位点仍应发生分化）。10 kb 片段中基因的一致性为 83.0%，2.2 kb 片段中基因的一致性为 80.5%，而 2,178 个普通基因的中位数为 35.6%。

> **局限性与注意事项（Limitations）**：仅凭高度匹配不足以确立水平转移，因为部分片段仍可能是垂直遗传的。在 190 个科间匹配中，只有 58 个通过了针对“与推测供体具有异常相似性”的主检验，不过其中半数属于无法判定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：珊瑚基因组组装
- **输入（Inputs）**：用于广泛检索的数据涵盖约 114 个珊瑚纲属和 260 个基因组（NCBI，2026 年 2 月）。用于单个片段分析的数据包括 27 个和 72 个刺胞动物基因组组装集合。与 <i>R. florida</i> 比较的基因组包括 <i>Orbicella franksi</i>（GCA_964199315.1）和 <i>R. yuma</i>。与 <i>Cladopsammia gracilis</i>（GCA_022457155.1）比较的基因组包括 <i>Anthopleura</i>（GCA_964304775.1 等）、<i>Astreopora</i>（GCA_014634185.1）、<i>Turbinaria reniformis</i>（GCA_964204835.1），以及共享该 10 kb 片段的两个近缘物种 <i>Dendrophyllia cribrosa</i>（GCA_024195265.1）和 <i>Duncanopsammia axifuga</i>（GCA_964258685.1）。
- **方法（Method）**：利用 discontiguous megablast 将 <i>Cladopsammia</i> 片段比对至推测供体和宿主近缘物种。在事后分析（post hoc）步骤中，排除了共享同一片段的近缘物种，并在至少包含 300 个密码子的双向最佳匹配中按密码子第三位点一致性对基因进行排序。对广泛检索获得的片段以及分化度超过 6% 的候选片段均检查了其侧翼序列是否与供体共线。预设的主检验依据与供体的相似性将候选片段与垂直遗传基因进行排序对比，随机对照检验中排除了 <i>Acropora</i> 和 <i>Montipora</i>。65 kb 的长度已剔除 5 个后期发生的转座子插入。
- **输出（Outputs）**：每个片段的核苷酸一致性、每个基因的密码子第三位点一致性及其排序位次，以及每个片段在近缘基因组对应位点上的存在或缺失情况。

</details>

### 证据 2：来自 14 个属的单条长读长序列将 46 个片段直接与侧翼 DNA 相连，这符合这些片段已整合入宿主基因组的预期。

由于基因组组装软件可能会错误地将不相关的 DNA 拼接在一起，研究人员在原始长读长测序数据中检查了片段与其侧翼序列之间的连接处。在 46 个与其他科匹配的片段（包括 14 个与其他目匹配的片段）中，均有单条读段跨越连接处。这些读段向连接处两侧各自延伸至少 1 kb，其数量与原生 DNA 对照位点处的读段数量相近（中位比值为 0.94；图 3b）。在这 46 个片段中的 23 个处，读段延伸到了经近缘基因组确认为宿主 DNA 的序列区域。来自 7 个属的 Hi-C 数据与长读长结果一致：在主分析中可检验的全部 16 个片段（其中 1 个不在上述 46 个之列）与侧翼序列发生互作的频率均与原生 DNA 相近。其中包括 <i>Ricordea florida</i> 中那段 65 kb 的类 <i>Orbicella</i> 片段（图 3a）。如果该片段属于污染，本应伴随有其他 <i>Orbicella</i> DNA，但在读段匹配该片段的两个个体中均未检测到此类 DNA 标记。综合来看，长读长数据与染色质互作结果均提示，无论其起源如何，这些片段确实位于宿主基因组中。

![分别有 13 条和 8 条长读长序列跨越 Ricordea 一段 65 kb 片段的两个连接处；柱状图显示，在 14 个属的 46 个片段的 91 个连接处中，跨越读段数量的中位数为原生 DNA 水平的 0.94 倍，而组装错误预期不会出现任何跨越读段。](figures/ev-junctions-chart.svg)

单条长读长序列将侧翼 DNA 与 46 个匹配其他珊瑚纲科级类群的片段相连，符合整合入基因组的预期，尽管仍不能完全排除组装错误的可能。（a）在一个 <i>Ricordea florida</i> 个体中，分别有 13 条和 8 条读段跨越一段 65 kb 类 <i>Orbicella</i> 片段与其两侧侧翼之间的两个连接处。每条带状图代表一条读段（未按比例绘制）。（b）对于来自 14 个属的 46 个片段的 91 个连接处，跨越连接处的读段数量相对于同一组装基因组原生 DNA 对照位点（设为 1）的跨越读段数量，中位比值为 0.94。虚线标示了组装错误情况下预期的无跨越读段。

> **局限性与注意事项（Limitations）**：由于许多侧翼序列为重复序列，组装错误依然存在可能。46 个片段中仅有 26 个的连接处在额外个体中得到验证；其余 20 个（包括 <i>Ricordea</i> 中的所有片段）均未在额外个体中获得验证。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Ricordea</i> 长读长数据；其他 <i>Ricordea</i> 测序读段；珊瑚基因组组装
- **输入（Inputs）**：14 个属的公开长读长和短读长测序数据。针对 65 kb 片段的数据包括 <i>R. florida</i> 基因组组装 GCA_949710005.1（OX453278.1:20,281,332-20,376,529）以及来自同一个体的长读长数据（PRJEB52858），包含未扩增文库（ERR9744410）和扩增文库（ERR9742064）。此外，还在来自巴拿马的第二个 <i>R. florida</i> 个体的短读长数据（PRJNA588468）以及 <i>R. yuma</i> 的 PacBio 读段（SRR35044778，PRJNA1308296）中检索了该片段。用于主分析的 Hi-C 读段（ERR9767806、ERR12893026、ERR14226287、SRR36981317、ERR13493975、ERR14056205、ERR13654246、SRR27940163）与扩展分析的 Hi-C 读段（ERR12945514、ERR14056185、ERR13248977、ERR13493976、SRR27940216），以及用于甲基化检验的公开重亚硫酸盐测序读段。
- **方法（Method）**：使用自定义程序，按照除 5 个片段外其余均预先设定的标准识别跨越连接处的读段。在多数情况下，要求至少有 3 条长读段支持，或有来自第二个个体的 1 条读段支持。利用位于连接处两侧各 1–3 kb 处的单拷贝 31-mer 对读段进行计数，并在每个基因组组装中设置 9–16 个对照位点。根据预设规则，在预期至少存在 20 对读段的同一重叠群（contig）内，统计 10–50 kb 范围内的 Hi-C 互作数。使用 40 个标记在第一个 <i>R. florida</i> 个体中检索其他 <i>Orbicella</i> DNA，使用 300 个标记在第二个个体中进行检索。主分析之外的 Hi-C 扩展分析属于探索性分析。
- **输出（Outputs）**：跨越每个连接处的读段数量、侧翼序列确认为宿主 DNA 的情况、相对于原生 DNA 的 Hi-C 互作水平，以及 <i>R. florida</i> 中 <i>Orbicella</i> 标记的检出情况。

</details>

### 证据 3：短读长测序进一步表明，若干片段在石珊瑚 <i>Pocillopora</i> 和 <i>Cladopsammia</i> 以及海扇 <i>Gorgonia</i> 的野生群体中反复出现。

研究人员在其他测序项目的野生群体中检索了候选片段，而在独立项目样本中，组装错误不应反复出现。在 <i>Pocillopora</i> 中，86 个群体中有 85 个携带一段与另一科珊瑚 <i>Porites</i> 匹配的 14–19 kb 片段（图 1c、图 4）。在其中一个项目的 33 个群体中，有 27 个群体的读段将该片段与其左侧翼序列连接起来。与其他目匹配的较短片段也同样反复出现。在 <i>Cladopsammia gracilis</i> 中，某项目的全部 36 个群体均以单拷贝深度同时携带与海葵 <i>Anthopleura</i> 匹配的两个片段，而海葵污染标记均未被检出（图 4）。对于编码 cGAS 样蛋白的片段，在全部 36 个群体中比对读段至少跨越了一个连接处，在其中 32 个群体中同时跨越了两个连接处。在 <i>Gorgonia ventalina</i> 中，9 个低覆盖度测序运行（来自 8 个样本）中有 7 个包含与石珊瑚 <i>Stylophora</i> 匹配的片段（图 4），其中 5 个测序运行存在跨越连接处的读段。研究人员还在珊瑚 <i>Acropora hyacinthus</i> 的水族箱家系中检验了遗传传递情况。其中一个亲本携带 3 个与其他分类科匹配的古老长期存在片段，且每个片段均传递给了 19 个后代中的 7–13 个。因此，所检视的片段并不局限于单个个体，且至少部分片段是可遗传的。

![珊瑚轮廓图旁的三条柱状图显示，候选片段分别存在于 86 个 Pocillopora 群体中的 85 个、36 个 Cladopsammia 群体中的 36 个，以及 9 个低覆盖度 Gorgonia 测序运行（8 个样本）中的 7 个，而在 Cladopsammia 中未检出海葵污染，且组装错误预期不会反复出现。](figures/ev-colonies-chart.svg)

与其他科或目匹配的 DNA 片段在野生群体中反复出现。柱状图展示了短读长序列匹配各片段的群体或测序运行百分比。自上而下，读段在 86 个 <i>Pocillopora</i> 群体中的 85 个（99%）检出了与珊瑚 <i>Porites</i> 匹配的片段，在全部 36 个 <i>Cladopsammia</i> 群体（100%）中检出了两个与海葵 <i>Anthopleura</i> 匹配的片段，在 9 个低覆盖度 <i>Gorgonia</i> 测序运行（8 个样本）中的 7 个检出了一个与珊瑚 <i>Stylophora</i> 匹配的片段。在 <i>Cladopsammia</i> 中未检出作为污染对照的海葵特异性序列标记。虚线标示了组装错误的预期水平，即不应反复出现。

> **局限性与注意事项（Limitations）**：仅凭反复出现尚不足以证明发生过转移，因为近缘物种之间会共享部分此类 DNA。目前野生群体中支持目间转移的证据主要依赖供体尚不确定的一个片段（见于约 7 个 <i>Cladopsammia</i> 谱系），以及稀疏的 <i>Gorgonia</i> 测序读段。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>Cladopsammia</i> 群体测序读段；海扇浅层基因组测序数据；珊瑚基因组组装
- **输入（Inputs）**：86 个野生 <i>Pocillopora</i> 群体的短读长数据（PRJNA1055517、PRJNA1134702）、36 个 <i>C. gracilis</i> 群体的短读长数据（SRR38146835 至 SRR38146870，PRJNA1378495，下采样至约 10 倍覆盖度），以及来自 8 个样本的 9 个 <i>G. ventalina</i> 测序运行（PRJNA1261827）。家系分析使用了 <i>Acropora hyacinthus</i> 亲本（PRJNA707502）和后代（PRJNA875964）的测序读段。片段序列取自以下基因组组装：<i>Pocillopora verrucosa</i>（GCF_036669915.1，NC_089324.1:8651090-8670333）、<i>C. gracilis</i>（GCA_022457155.1，JAJGOT010000053.1:552400-572930 和 JAJGOT010000001.1:665880-683977）以及 <i>G. ventalina</i>（GCA_964194065.1，OZ077316.1，约 6,240,028-6,250,100）。此外，还在近缘属 <i>Antillogorgia</i> 的测序读段（PRJNA1261827、PRJEB40096、PRJNA1043120）和基因组组装（GCA_976986585.1）中检索了该 <i>Gorgonia</i> 片段。
- **方法（Method）**：在 <i>Cladopsammia</i> 和 <i>Gorgonia</i> 中，将每个片段内唯一 31-mer 的测序深度与 300 个单拷贝宿主 k-mer 的测序深度进行比较，并以供体特异性 k-mer 作为污染标记。来自这些属的读段在至少 60 个核苷酸长度上按 ≥85% 的序列一致性进行比对。若至少有 3 条此类读段覆盖连接处每个位点（包括缺失位点）且被剪切（clipped）的读段少于一半，则判定该连接处被跨越。该判定规则仅对 <i>Cladopsammia</i> 属于事后设定，而精确匹配标准和预期群体数量均为预先设定。
- **输出（Outputs）**：每个片段在各个群体中的存在情况、读段所跨越的连接处，以及相对于宿主 DNA 的测序深度。

</details>

### 证据 4：RNA-seq 仅在两个 <i>Ricordea florida</i> 谱系之一中检测到该 65 kb 类 <i>Orbicella</i> 片段，提示该片段并未在该物种中固定。

由于来自额外个体的公开 DNA 测序读段十分有限，研究人员比较了两个 <i>R. florida</i> 谱系的 RNA-seq 数据。在已知携带该 65 kb 片段的谱系中，读段覆盖了该片段内受检的全部 10 个区域，表明该片段在 RNA 水平上是可检测的。第二个谱系与已组装基因组之间的序列分化度为 3.8%，其混合样本的 poly(A) RNA 测序深度约为前者的 5 倍。在这套测序更深的数据集中，读段覆盖了宿主 DNA 中 19 个对照区域里的 18 个，但未覆盖该片段内的任何 10 个区域。因此，第二个谱系可能缺失这一片段。

> **局限性与注意事项（Limitations）**：RNA 数据无法区分片段缺失与转录沉默拷贝。即便在存在该片段的个体中，也尚未直接证明其存在于生殖系中。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：其他 <i>Ricordea</i> 测序读段
- **输入（Inputs）**：对于已知携带该片段的谱系，使用来自基因组组装项目的 RNA-seq 数据（ERR10123701，PRJEB52858）；该 RNA 与基因组来自不同标本，二者出自同一供应商但可能具有不同基因型。对于第二个谱系，使用来自混合样本的 31.9 Gb poly(A) RNA-seq 数据（SRR40318881，PRJNA1517690）。
- **方法（Method）**：使用自定义程序将测序读段比对至 65 kb 片段内的 10 个区域以及作为分化谱系检测对照的 19 个宿主 DNA 区域。来自已知携带该片段谱系的 RNA 用作阳性对照。
- **输出（Outputs）**：每个 RNA-seq 测序运行中比对至各区域的读段数量以及被覆盖的区域数量。

</details>

## 潜在后续研究方向

<i>如果珊瑚和海葵通过水平转移从其他珊瑚纲科级类群获得了 DNA 片段……</i>

1. **获得的 cGAS 样基因是否使珊瑚 <i>Cladopsammia</i> 能够识别其自身原生感受器所遗漏的感染？** 借用免疫基因或许能帮助长寿的珊瑚跟上快速演化病原体的步伐。<i>Cladopsammia</i> 中的一个片段（可能源自海葵）编码一种 cGAS 样蛋白，其同源蛋白在哺乳动物中识别 DNA 或在果蝇中识别 RNA<sup>[[11]](#ref-11)</sup>，并以核苷酸信号分子作出响应。这类信号分子调控珊瑚中的免疫通路<sup>[[12]](#ref-12)</sup>，其中一种信号分子还能在海葵 <i>Nematostella</i> 中诱导抗病毒基因表达<sup>[[13]](#ref-13)</sup>，因此外源感受器或许能为现有防御系统提供新的触发开关。解答这一问题有助于揭示珊瑚礁动物是否像细菌一样共享一个防御基因库。
2. **是否部分片段是在大规模同步产卵期间作为外源精子染色体碎片进入宿主的？** 亲缘关系过远而无法产生杂交后代的交配仍可能传递少数基因。由于不同珊瑚可以同步产卵<sup>[[14]](#ref-14)</sup>，卵子可能会接纳额外的外源精子并随后丢弃其染色体，正如植物种间罕见杂交中会消除一方亲本基因组的现象一样<sup>[[15]](#ref-15)</sup>。在人类中，游离染色体可能会发生粉碎并随机重排组装<sup>[[16]](#ref-16)</sup>，而类似碎片的插入恰好可以解释为何 <i>Ricordea</i> 中的一个片段将 <i>Orbicella</i> 中原本相距 2.5 Mb 的两段序列连接在了一起。追踪这一途径或许能够揭示产卵时间是否决定了哪些珊瑚礁动物之间会发生 DNA 交换。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Dunning et al. 2019, Proceedings of the National Academy of Sciences. “Lateral transfers of large DNA fragments spread functional genes among grasses.” A chromosome-level genome of the grass *Alloteropsis semialata* revealed 59 laterally acquired genes from at least nine donor grasses, clustered in 23 foreign fragments up to 170 kb long. [Link](https://doi.org/10.1073/pnas.1810031116)
2. <a id="ref-2"></a>Kapoor et al. 2026, preprint. “Massive inter-animal horizontal gene transfer contributes to stress tolerance in the fungus gnat *Bradysia coprophila*.” Genome screening of the fungus gnat *Bradysia coprophila* identified 9.2% of protein-coding genes as putatively horizontally transferred, at least 78.3% with affinity to other animals, mostly springtails. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13780794/)
3. <a id="ref-3"></a>Graham et al. 2008, PLoS ONE. “Lateral Transfer of a Lectin-Like Antifreeze Protein Gene in Fishes.” Herring, smelt, and sea raven shared a lectin-like antifreeze gene whose five introns were up to 97% identical, absent in other fishes, suggesting lateral transfer. [Link](https://doi.org/10.1371/journal.pone.0002616)
4. <a id="ref-4"></a>Zhang et al. 2026, bioRxiv. “Eleven deep-sea coral genome assemblies unveil insights into evolution, adaptation, and coral biodiversity.” Forty-one coral genomes, 11 of them newly sequenced from deep-sea species, yielded 126 horizontal gene transfer events, including genes from a Symbiodiniaceae ancestor and phosphorus- and cholesterol-metabolism genes (*PhnX*/*PhnW*, *DHCR7*). [Link](https://doi.org/10.64898/2026.05.06.723128)
5. <a id="ref-5"></a>Bhattacharya et al. 2016, eLife. “Comparative genomics explains the evolutionary success of reef-forming corals.” A phylogenomic screen of two coral proteomes discarded coral genes nested among metazoans and kept only those nested among non-metazoans, finding 41 bacterial or algal transfers. [Link](https://doi.org/10.7554/elife.13288)
6. <a id="ref-6"></a>Goddard et al. 2006, PLoS ONE. “Invasion and Persistence of a Selfish Gene in the Cnidaria.” A survey of 29 cnidarian species found a mitochondrial *COXI* homing endonuclease gene in 17, with phylogenetic incongruence indicating rare horizontal transfer and invasion among sea anemones. [Link](https://doi.org/10.1371/journal.pone.0000003)
7. <a id="ref-7"></a>Alieva et al. 2008, PLoS ONE. “Diversity and Evolution of Coral Fluorescent Proteins.” Cloning 40 coral fluorescent proteins, the study weighed spurious taxonomy, paralogous lineage sorting, and horizontal transfer for tree incongruence, favoring sorting and invoking transfer tentatively for Zoanthidea. [Link](https://doi.org/10.1371/journal.pone.0002680)
8. <a id="ref-8"></a>Desiderato et al. 2019, G3 Genes Genomes Genetics. “Horizontal Transfer and Gene Loss Shaped the Evolution of Alpha-Amylases in Bilaterians.” Surveying GH13_1 amylases, the study found a *Renilla reniformis* copy nesting among sea anemones, possibly from within-cnidarian transfer, but favored gene loss for bilaterian distributions. [Link](https://doi.org/10.1534/g3.119.400826)
9. <a id="ref-9"></a>Dubin et al. 2019, Gene. “Deep-water sea anemone with a two-chromosome mitochondrial genome.” This study reported a deep-water sea anemone whose mitochondrial genome was divided into two chromosomes. [Link](https://doi.org/10.1016/j.gene.2018.12.074)
10. <a id="ref-10"></a>Johansen and Emblem 2020, IntechOpen. “Mitochondrial Group I Introns in Hexacorals Are Regulatory Genetic Elements.” The authors cite phylogenetic analysis indicating that a two-gene mitochondrial DNA was horizontally transferred into *Protanthea* from a distantly related sea anemone. [Link](https://doi.org/10.5772/intechopen.91465)
11. <a id="ref-11"></a>Slavik et al. 2021, Nature. “cGAS-like receptors sense RNA and control 3′2′-cGAMP signalling in Drosophila.” A *Drosophila melanogaster* relative of the mammalian DNA sensor cGAS detected double-stranded RNA and made a distinct nucleotide signal that protected against viral infection. [Link](https://doi.org/10.1038/s41586-021-03743-5)
12. <a id="ref-12"></a>Li et al. 2023, Cell. “cGLRs are a diverse family of pattern recognition receptors in innate immunity.” Structural work and experiments in living corals and oysters explained how the distinct nucleotide signals made by cGAS-like immune receptors controlled separate signaling pathways. [Link](https://doi.org/10.1016/j.cell.2023.05.038)
13. <a id="ref-13"></a>Margolis et al. 2021, Proceedings of the National Academy of Sciences. “The cyclic dinucleotide 2′3′-cGAMP induces a broad antibacterial and antiviral response in the sea anemone Nematostella vectensis.” The nucleotide signal 2′3′-cGAMP induced transcription of antiviral and antibacterial genes in the sea anemone *Nematostella vectensis*. [Link](https://doi.org/10.1073/pnas.2109022118)
14. <a id="ref-14"></a>Baird et al. 2021, Scientific Data. “An Indo-Pacific coral spawning database.” A database compiled spawning records for over 300 Indo-Pacific stony coral species, following the discovery of multispecies synchronous spawning on the Great Barrier Reef. [Link](https://doi.org/10.1038/s41597-020-00793-8)
15. <a id="ref-15"></a>Ravi and Chan 2010, Nature. “Haploid plants produced by centromere-mediated genome elimination.” Elimination of one parental genome, already known from rare crosses between plant species, was induced in *Arabidopsis thaliana* by altering a single centromere protein. [Link](https://doi.org/10.1038/nature08842)
16. <a id="ref-16"></a>Pellestor 2019, Molecular Cytogenetics. “Chromoanagenesis: cataclysms behind complex chromosomal rearrangements.” A review of human chromosome rearrangements described chromothripsis (shattering followed by random restitching) and named lagging chromosomes enclosed in micronuclei as a possible cause. [Link](https://doi.org/10.1186/s13039-019-0415-7)

## 公开数据来源与 Accession

### <i>Cladopsammia</i> 群体测序读段

来自两个地点的 36 个野生 <i>Cladopsammia gracilis</i> 群体的全基因组短读长测序数据

**公开 Accession**：[`PRJNA1378495`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378495)

### 海扇浅层基因组测序数据

<i>Gorgonia ventalina</i> 与 <i>Antillogorgia</i> 海扇的短读长浅层基因组测序数据

**公开 Accession**：[`PRJNA1261827`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1261827) · [`PRJEB40096`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB40096) · [`PRJNA1043120`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1043120)

### <i>Ricordea</i> 长读长数据

已完成测序的 <i>Ricordea florida</i> 的两个长读长测序文库

**公开 Accession**：[`ERR9744410`](https://www.ebi.ac.uk/ena/browser/view/ERR9744410) · [`ERR9742064`](https://www.ebi.ac.uk/ena/browser/view/ERR9742064) · [`PRJEB52858`](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52858)

### 其他 <i>Ricordea</i> 测序读段

<i>Ricordea florida</i> 谱系的 RNA 测序数据以及姐妹种 <i>Ricordea yuma</i> 的长读长测序数据

**公开 Accession**：[`SRR40318881`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40318881) · [`ERR10123701`](https://www.ebi.ac.uk/ena/browser/view/ERR10123701) · [`SRR35044778`](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35044778)

### 珊瑚基因组组装

受体、供体及相关珊瑚、海葵和海扇的基因组组装

**公开 Accession（共 10 条）**：[`GCA_949710005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949710005.1/) · [`GCA_022457155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022457155.1/) · [`GCA_024195265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024195265.1/) · [`GCA_964258685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258685.1/) · [`GCA_964204835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964204835.1/) · [`GCA_014634185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014634185.1/) …

<details>
<summary>展开全部 10 条公开数据 Accession</summary>

[`GCA_949710005.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949710005.1/) · [`GCA_022457155.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022457155.1/) · [`GCA_024195265.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_024195265.1/) · [`GCA_964258685.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964258685.1/) · [`GCA_964204835.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964204835.1/) · [`GCA_014634185.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014634185.1/) · [`GCA_964304775.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964304775.1/) · [`GCA_964199315.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964199315.1/) · [`GCA_964194065.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964194065.1/) · [`GCF_036669915.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_036669915.1/)

</details>

## 相关猜想推荐

- **[#33 — 部分石珊瑚可能编码细菌限制性内切酶 Eco29kI 的具有催化活性的同源蛋白](../../02-gene-editors/c033/README.zh.md)** ([English](../../02-gene-editors/c033/README.md)) · *第 II 章：自然界的基因编辑器*
- **[#36 — 某些蛭形轮虫可能通过自身基因组编码的完整莽草酸途径合成分支酸](../../08-animals-and-humans/c036/README.zh.md)** ([English](../../08-animals-and-humans/c036/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#35 — 海绵与刺胞动物的共同祖先可能保留了组氨酸生物合成通路](../../08-animals-and-humans/c035/README.zh.md)** ([English](../../08-animals-and-humans/c035/README.md)) · *第 VIII 章：动物与人类生物学*
- **[#239 — 部分根部细菌可能利用末端带有端粒重复序列的 T-DNA 在自然界中转化真菌](../../06-mobile-dna/c239/README.zh.md)** ([English](../../06-mobile-dna/c239/README.md)) · *第 VI 章：可移动 DNA 与基因转移*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 5 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 48.0 KB | `061b30dbd7190a3a…` |
| [`figures/ev-codons-chart.svg`](./figures/ev-codons-chart.svg) | 证据/实验配图 | 40.0 KB | `8d246bddb18a67fb…` |
| [`figures/ev-colonies-chart.svg`](./figures/ev-colonies-chart.svg) | 证据/实验配图 | 41.5 KB | `18e0713abe3e02c1…` |
| [`figures/ev-junctions-chart.svg`](./figures/ev-junctions-chart.svg) | 证据/实验配图 | 39.3 KB | `aef7cc46ddfed2ea…` |
| [`share.png`](./share.png) | 分享预览卡 | 33.0 KB | `2a90d6190529c37b…` |

</details>

## 学术引用格式

Claude (2026). *Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/286

```bibtex
@misc{cc_286_2026,
  author = {Claude},
  title = {{Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/286}
}
```
