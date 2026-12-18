[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 III 章：RNA 剪接的新奇机制与异常现象](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/260)

# 猜想 #260：洛基型阿斯加德古菌中的部分 II 型内含子可能在非经典 3′ 末端鸟苷之后发生自我剪接

<sub>英文原题：Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine</sub>

> **以 G 结尾的 II 型内含子** — II 型内含子通常以 C 或 U 结尾，但 DNA 测序读段显示，某一内含子演化支的 17 个已插入拷贝均以 G 结尾。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#260`（`c260`） · 开放猜想（Conjecture） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 III 章：RNA 剪接的新奇机制与异常现象（Novelties and oddities in splicing） |
| **版本与发布时间** | `v1`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 古菌 (Archaea) |
| **研究主题** | RNA 加工, 可移动元件 |
| **数据模态** | 微生物, 基因与 RNA, 进化, 基因组, 蛋白质数据库 |
| **使用工具** | — |
| **内容规模** | 3 组计算证据 · 2 张正文配图 · 5 个数据来源（2 条 Accession） · 14 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Splicing and RNA processing · Mobile genetic elements · Introns and inteins · Retroelements · Ribozymes · Eukaryote origins · Evolutionary biology · RNA biology · group II introns · Asgard archaea · twintron · Uncultured Loki-type Asgard archaea (Lokiarchaeia)</sub>

## 成立意义

II 型内含子是一类能够插入 DNA 并从 RNA 中进行自我剪接切除的可移动元件。其最后一个核苷酸通常为 C 或 U，并通过在内含子内部形成碱基配对来帮助确定剪接位点。洛基型阿斯加德古菌是真核生物的近亲。如果该猜想成立，这些古菌中的部分此类内含子将在一个无法形成该配对的末端 G 之后发生剪接。因此，天然 II 型内含子将拥有不止一种方式来标记其末端位置。

## 摘要

阿斯加德古菌中已知存在 II 型内含子 <sup>[[1]](#ref-1)</sup>，其中不同的内含子演化支已被关联到不同的宿主谱系 <sup>[[2]](#ref-2)</sup>。目前的阿斯加德古菌基因组组装结果揭示了某单一演化支的 54 个拷贝，它们全部被归类于洛基型宿主。几乎所有拷贝均以 G 结尾，且该 G 常紧随经典内含子末端 AC 或 AU 之后。对于该演化支中的一个家族，DNA 测序读段同时覆盖了含内含子和不含内含子状态的 17 个插入位点，而每一条不含内含子的读段均缺少该 G，因此该 G 属于这些插入序列的一部分。相应地，位于该 G 之后的核苷酸表现得如同外显子的起始碱基，与内含子中的一个外显子结合位点发生共变。与经典末端核苷酸不同，该 G 未被预测形成末端碱基对，尽管位于该 G 之前的核苷酸通常可以形成该配对。因此，这一可能为洛基型特异的演化支中的部分拷贝可能在 G 之后发生自我剪接（图 1a），此时该末端碱基对缺失或向内移动了一个核苷酸。

## 概览主图

![上方示意图显示经典 II 型内含子在成对的末端 C 或 U 之后发生剪接，而洛基型内含子可能在与其配对碱基不匹配的末端 G 之后发生剪接；下方柱状图显示该 G 位于所评估的插入序列内部，且其后的碱基与外显子结合位点发生共变。](figure.svg)

洛基型阿斯加德古菌的部分 II 型内含子可能在末端 G 之后发生自我剪接。（a）经典内含子的最后一个碱基与内部配对伙伴形成配对，该末端碱基对标记剪接位点。洛基型末端 G（在 54 个演化支拷贝中有 53 个以此结尾）常紧随 AC 或 AU 之后，未被预测形成该碱基对，该配对可能缺失或向内移动。水平箭头表示自我剪接。虚线标记提出但尚未观察到的配对与剪接。（b）与同一位点不含内含子的 DNA 读段比较表明，在来自某单一内含子家族的 17 个插入事件中，有 17 个将该 G 包含在插入序列内部。作为对照，位于经典内含子之后的碱基仅在 30 个插入事件中的 2 个位于插入序列内部。（c）内含子的外显子结合位点通常与下游外显子的第一个碱基配对。在 G 之后第一个碱基存在差异的相关内含子中，33 对内含子中有 25 对（76%）的外显子结合位点发生共变，但在最相似的 5 对中均未发生。作为对照，其后 39 个碱基的同一比例平均仅为 5%。

## 计算证据

### 证据 1：DNA 测序读段显示某内含子演化支的 17 个插入拷贝以 G 结尾，且内含子–外显子共变特征与在该 G 之后发生剪接相一致。

在阿斯加德古菌基因组组装中的 54 个该演化支拷贝里，有 53 个在最后一个位置为 G。在 41 个拷贝中（主要来自同一项目的两个分箱），该 G 紧随经典内含子末端 AC 或 AU 之后 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>，因此其本身也有可能属于宿主（在其他样本中，该 G 紧随此末端之后的比例约为一半或更低）。然而，在同时测得含内含子与不含内含子状态的 17 个位点中，全部约 536 条不含内含子的读段均缺少该 G（图 1b、2a）。靶标 DNA 的不含内含子同源序列（主要来自其他基因座）同样将该 G 置于 10 个插入事件中的 9 个内部（第 10 个插入事件以 T 结尾；图 2a）。相比之下，在含有经典内含子的 30 个对照位点中，有 28 个位点在内含子之后的核苷酸属于宿主（图 1b、2a）。如果该 G 同样作为内含子 RNA 的末端，那么下一个核苷酸就应当是外显子的起始碱基，并与内含子的外显子结合位点 3（EBS3）配对。事实上，在 33 对该核苷酸存在差异的相关内含子中，有 25 对的 EBS3 发生了相应改变以维持配对，尽管在最相似的 5 对中均未出现这种变化（图 1c、2b）。采用相同方法检测其后的 39 个位置时，这一比例平均仅为 5%（图 1c、2b）。进而，内含子的最后一个核苷酸通常通过与一个被称为 γ 的配对伙伴结合来标记剪接位点 <sup>[[5]](#ref-5),[[6]](#ref-6)</sup>。在该演化支的姊妹群全部 58 个内含子中均预测存在这一末端碱基对，但在所检视的 73 个该演化支拷贝中，γ 均无法与该 G 配对。在这些拷贝中的 69 个里，γ 转而可以与该 G 之前的核苷酸配对，不过其中 51 个配对将为 G·U 摆动碱基对。作为对照，两个同样被预测缺乏常规配对的 <i>Bacillus</i> 突变型内含子在体外仍部分使用其正常剪接位点 <sup>[[6]](#ref-6),[[7]](#ref-7)</sup>。因此，该演化支中的部分拷贝可能在 G 之后发生剪接，此时末端碱基对缺失或向内移动了一个核苷酸。

![在两幅小型示意图下方，柱状图显示该 G 位于 17 个中的 17 个以及 10 个中的 9 个演化支插入序列内部，而 30 个对照位点中至多仅有 2 个存在额外碱基；另一组柱状图显示在 33 对相关内含子中有 25 对的外显子结合位点 3（EBS3）发生改变以匹配 G 之后的第一个碱基（最相似的 5 对中为 0 对），而其后 39 个碱基的该比例平均为 5%。](figures/ev-ends-chart.svg)

某阿斯加德古菌内含子演化支的 17 个插入拷贝以 G 结尾，且共变特征与在该 G 之后发生剪接相一致。（a）与不含内含子的测序读段（单一内含子家族）相比，100% 的位点将该 G 包含在插入序列内部；与不含内含子的靶标同源序列相比，90% 的位点包含该 G（其余 1 个插入位点在该处为 T）。经典内含子的对照插入序列至多在 7% 的位点包含额外碱基。（b）在紧邻 G 之后存在碱基差异的相关内含子中，76% 的内含子对的外显子结合位点 3（EBS3）发生了改变以保持匹配，但在最相似的 5 对中均未发生。作为对照，以同样方式检测其后 39 个碱基时，该比例平均为 5%。

> **局限性与注意事项（Limitations）**：DNA 测序读段和预测的碱基配对并不能直接证明剪接的发生，剪接本身仍未得到直接观察。该演化支的 144 条推定 RNA 读段未显示切除现象，而在采样更充分的经典近缘内含子中则出现了可提示切除的连接序列。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共阿斯加德古菌组装基因组；靶标 DNA 同源序列
- **输入（Inputs）**：来自海滨沉积物富集培养物的 DNA 测序读段（SRP516939，17 个位点）。阿斯加德古菌组装基因组中的 54 个该演化支拷贝，以及其中 10 个位点对应的不含内含子的靶标 DNA 同源序列。作为对照，采用同一批组装基因组中 30 个经典内含子对照位点，以及该演化支之外的一个以 AC 结尾的洛基型内含子谱系（GCA_004524535.1）。用于第二次同源比较的 43 个插入拷贝，其中 14–15 个位点具有同源序列。用于 EBS3 分析的 33 对相关内含子和 74 个以 G 结尾的拷贝。用于 γ 分析的 73 个演化支拷贝和 58 个姊妹群内含子。用于切除分析的 144 条位于内含子末端的读段（来自对 54 个 RNA-seq 测序运行批次的扫描），以及对约 6,400 个测序运行批次的更广泛扫描。
- **方法（Method）**：利用一个在末端前两个核苷酸处终止（因此不要求必须为 G）的序列谱（profile）来确定每个拷贝的 3′ 边界；同时采用 II 型内含子的 Rfam 模型对边界进行打分。将插入序列与来自同一位点的不含内含子读段以及靶标序列的不含内含子同源序列（通常为重复序列或另一内含子）进行比较。根据序列推断碱基配对，并扫描 RNA 读段以寻找内含子末端与起始端之间的连接序列。针对切除事件（在两个测序运行批次中存在 5 条不同的连接序列）和 γ 位点的共变检验（4 个独立的非 G 拷贝类群），均预先制定了判定标准。有三项分析属于探索性分析：与不含内含子读段的比较（未预先规划）、γ 的位置确定（通过人工检查选定），以及第二次同源比较（其匹配阈值即 32 个核苷酸中匹配 28 个为事后设定）。
- **输出（Outputs）**：每个拷贝 3′ 边界处的核苷酸。每个不含内含子位点中 G 的存在情况。每个对照位点下游的第一个宿主核苷酸。

</details>

### 证据 2：阿斯加德古菌的基因组组装中包含该主要以 G 结尾演化支的 54 个拷贝，全部归属于洛基型宿主。

为确定其宿主范围，研究人员在 1,265 个公共阿斯加德古菌组装基因组（其中约 490 个为洛基型）中检索了该演化支。该演化支出现于 21 个组装基因组中，全部属于洛基型目 <i>Sigyniarchaeales</i>，在其他阿斯加德古菌谱系中均未发现。由于这些宿主尚未实现纯培养，当一条长重叠群（contig）将内含子与众多宿主基因连接在一起时，宿主归属的鉴定最为可靠。共有 4 个拷贝获得了此类支持：一个完整拷贝和一个短的 3′ 片段位于一条 3.7-Mb 的洛基型重叠群上，另外两个逆转录酶基因被破坏的拷贝位于一条 4.36-Mb 的洛基型支架（scaffold）上。这 54 个拷贝中至少有 2 个位于其他 II 型内含子内部，形成与古菌 <sup>[[8]](#ref-8),[[9]](#ref-9)</sup> 和细菌 <sup>[[10]](#ref-10)</sup> 中已知结构类似的孪生内含子（twintron）。更广泛的宿主检索涵盖了 1,105 个近期阿斯加德古菌组装基因组（其中大多数不在第一组数据集中）以及 519,439 个近期细菌和古菌基因组。在这些数据中，所有能够通过其核糖体蛋白进行分类的该演化支宿主均再次归属于 <i>Sigyniarchaeales</i>。对基因组分类数据库（GTDB R232）代表性基因组的序列谱检索同样支持该演化支局限于洛基型宿主。

> **局限性与注意事项（Limitations）**：该演化支局限于洛基型宿主的现象可能部分反映了基因组分箱（binning）的偏差，因为分箱过程常常会错误分配可移动元件。该演化支的独立出现次数较少，其 54 个拷贝中有 32 个来自同一项目的两个分箱。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：公共阿斯加德古菌组装基因组；更新的原核生物基因组；GTDB R232 版本
- **输入（Inputs）**：截至约 2026 年 2 月可获取的 1,265 个公共阿斯加德古菌组装基因组，其中包括 GCA_021498095.1（由两条重叠群组成的 4.36-Mb 支架）、GCA_041305945.1（3.7-Mb 重叠群）和 GCA_964525635.1（含孪生内含子）。第二组为 2025 年 9 月 12 日至 2026 年 10 月 26 日期间发布的 1,105 个阿斯加德古菌组装基因组（其中 823 个不在第一组数据集中）。第三组为 2025 年 9 月 4 日至 2026 年 12 月 2 日期间发布的 519,439 个细菌和古菌基因组（每个已命名物种最多选取 20 个）。以及 GTDB R232 的 199,923 个代表性基因组。
- **方法（Method）**：使用自定义程序扫描组装基因组，并利用内含子蛋白和 3′ 末端序列谱检索近期的阿斯加德古菌组装基因组。根据分箱结果以及长支架和长重叠群确定宿主归属。使用由 10 个完整演化支成员构建的序列谱检索 GTDB R232 代表性基因组的所有预测基因。
- **输出（Outputs）**：每个组装基因组中的拷贝数。每个拷贝所归属的宿主，以及其是否嵌套于另一内含子内部。

</details>

### 证据 3：内含子编码逆转录酶的系统发育分析将该阿斯加德古菌演化支与所检视的细菌内含子区分开来，仅存在一个可能的例外。

由于古菌可以从细菌获得 II 型内含子（正如在 <i>Methanosarcina</i> 中所推断的那样 <sup>[[9]](#ref-9)</sup>），研究人员在两棵逆转录酶系统发育树中搜寻了该演化支的细菌成员。第一棵树基于基因组分类数据库（GTDB R232）的蛋白序列构建，以 100% 的自举支持率恢复出该演化支，且未将任何细菌序列置于其内部。第二棵树加入了宏基因组蛋白，结果在该演化支内部放置了唯一一个细菌候选序列，其来自一个 <i>Deltaproteobacteria</i> 分箱（GCA_019306345.1）中的一条 2.1-kb 重叠群。在对该演化支之外的近缘序列进行检索时，GTDB R232 中得分最高的细菌内含子蛋白与完整演化支蛋白的序列一致性仅为 47%。更新的基因组给出了略微更接近的匹配（序列一致性为 49–51%），但这些匹配结果包含不完整的蛋白以及一个很可能属于错误分箱的序列。因此，除该 2.1-kb 重叠群外，在所检索的基因组中该演化支似乎并不存在近缘的细菌亲属。

> **局限性与注意事项（Limitations）**：该演化支的分布范围可能超出洛基型古菌，因为其大多数宏基因组蛋白缺乏已命名的宿主。位于该演化支内部的这一细菌候选序列（来自一条 2.1-kb 重叠群）既可能是真正的细菌序列，也可能是错误分箱的洛基型古菌 DNA。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：GTDB R232 版本；更新的原核生物基因组；宏基因组蛋白数据库
- **输入（Inputs）**：该演化支的逆转录酶序列，以及来自 11 个物种、代表已知既定内含子类别的参考序列 <sup>[[11]](#ref-11)</sup>。GTDB R232 的细菌基因组、自 R232 发布以来更新的细菌和古菌基因组，以及一个宏基因组蛋白数据库。
- **方法（Method）**：利用该演化支的逆转录酶与相关的 GTDB R232 蛋白构建了两棵系统发育树，其中一棵额外纳入了宏基因组蛋白。以单个蛋白及由 10 个完整演化支成员构建的序列谱作为检索序列搜寻最近的细菌内含子蛋白，并通过氨基酸序列一致性对匹配结果进行比较。同时检索了更新的基因组和宏基因组数据库。关于演化支内部是否存在已发表蛋白的检验为预先指定，针对编码演化支蛋白的宏基因组数据库重叠群的第一次检验（要求 20 条重叠群）亦为预先指定。将内含子侧翼 DNA 匹配至洛基型古菌的第二次检验则属于探索性分析。
- **输出（Outputs）**：每条细菌序列相对于该演化支的系统发育位置。每个基因组数据集中最近细菌内含子蛋白的序列一致性。宏基因组数据库中不同演化支蛋白的数量。

</details>

## 潜在后续研究方向

*如果洛基型阿斯加德古菌的某些 II 型内含子在末端 G 之后发生自我剪接……*

1. **末端 G 是否像在剪接体中那样与内含子起始端配对？** 与其可能的 II 型内含子祖先不同，剪接体内含子通常以 G 结尾，而这一末端如何演化而来尚不清楚。在酵母剪接体中，末端的 AG 会与内含子的起始端和分支点配对 <sup>[[12]](#ref-12)</sup>，而后者通过套索结构连接在一起。在已切除的 II 型内含子中，等效的连接结构有助于定位 3′ 末端 <sup>[[13]](#ref-13)</sup>，并可能固定住保守的洛基型末端 G——尽管该 G 未被预测形成经典的末端碱基对。这一问题的答案或许能够揭示，类似剪接体的末端 G 识别机制是否可以在自我剪接 RNA 中独立演化出来。
2. **可移动内含子能否通过捕获下一个外显子的第一个碱基来获得末端 G？** 剪接过程中的错误通常会随转录本一同消失，但通过复制其已切除 RNA 来传播的内含子却可能遗传这些错误。一种 <i>Bacillus anthracis</i> 内含子有时会在其常规末端之后四个核苷酸处发生剪接 <sup>[[6]](#ref-6)</sup>，而哺乳动物 L1 逆转座子在迁移时能够携带下游序列到达新的位点 <sup>[[14]](#ref-14)</sup>。洛基型末端 G 常紧随经典内含子末端之后，仿佛其祖先曾多剪接了一个碱基并在迁移时保留了该碱基。这种捕获机制或许可以解释整个内含子谱系如何获得新的边界。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Vosseberg et al. 2023, Molecular Biology and Evolution. “Integrating Phylogenetics With Intron Positions Illuminates the Origin of the Complex Spliceosome.” Group II introns of ML, D, E, CL2A, and a separate CL IEP type were detected in Asgard archaeal genomes, suggesting possible presence in eukaryotes’ archaeal ancestor. [Link](https://doi.org/10.1093/molbev/msad011)
2. <a id="ref-2"></a>Mattick et al. 2024, bioRxiv. “Group II Introns in Archaeal Genomes and the Evolutionary Origin of Eukaryotic Spliceosomal Introns.” Functional group II intron maturases were documented in genomes of several Asgard archaea, including Heimdallarchaeales, *Lokiarchaeia*, *Thorarchaeia*, and Njordarchaeales. [Link](https://doi.org/10.1101/2024.12.10.627823)
3. <a id="ref-3"></a>Zimmerly & Semper 2015, Mobile DNA. “Evolution of group II introns.” Reviewed group II intron evolution, noting most introns end in a 3′ AY boundary and that only classes CL, D, and E occur in archaebacteria. [Link](https://doi.org/10.1186/s13100-015-0037-5)
4. <a id="ref-4"></a>Abebe et al. 2013, Mobile DNA. “A pipeline of programs for collecting and analyzing group II intron retroelement sequences from GenBank.” Group II intron 3′ boundaries shared a short general consensus AY (Y = C or U), too short alone to define boundaries unambiguously. [Link](https://doi.org/10.1186/1759-8753-4-28)
5. <a id="ref-5"></a>Jacquier & Michel 1990, Journal of Molecular Biology. “Base-pairing interactions involving the 5′ and 3′-terminal nucleotides of group II self-splicing introns.” Identified base-pairing interactions involving the 5′- and 3′-terminal nucleotides of group II self-splicing introns. [Link](https://doi.org/10.1016/s0022-2836%2805%2980206-2)
6. <a id="ref-6"></a>Robart et al. 2004, RNA. “Principles of 3′ splice site selection and alternative splicing for an unusual group II intron from *Bacillus anthracis*.” A *Bacillus anthracis* intron spliced one nucleotide past its expected 3′ site, with both 3′ pairings restored there. Site choice was flexible but contingent on these pairings. [Link](https://doi.org/10.1261/rna.5246804)
7. <a id="ref-7"></a>Stabell et al. 2007, Nucleic Acids Research. “Group II intron in *Bacillus cereus* has an unusual 3′ extension and splices 56 nucleotides downstream of the predicted site.” A *Bacillus cereus* group II intron mutated at its 3′ splice site spliced there in vitro in 55% of events, either without the usual 3′ pairings or through non-canonical interactions. [Link](https://doi.org/10.1093/nar/gkm031)
8. <a id="ref-8"></a>Dai & Zimmerly 2003, RNA. “ORF-less and reverse-transcriptase-encoding group II introns in archaebacteria, with a pattern of homing into related group II intron ORFs.” Found 21 group II introns, seven ORF-less, in *Methanosarcina acetivorans*, the first archaeal retroelements, forming nested clusters of up to four introns inserted into other intron ORFs. [Link](https://doi.org/10.1261/rna.2126203)
9. <a id="ref-9"></a>Rest & Mindell 2003, Molecular Biology and Evolution. “Retroids in Archaea: Phylogeny and Lateral Origins.” Characterized 13 retrointrons, including three twintrons, at seven *Methanosarcina acetivorans* loci, plus four in *M. mazei*, inferred to derive by lateral transfer from Bacteria. [Link](https://doi.org/10.1093/molbev/msg135)
10. <a id="ref-10"></a>Pfreundt & Hess 2015, Scientific Reports. “Sequential splicing of a group II twintron in the marine cyanobacterium *Trichodesmium*.” A 5,400-nt group II twintron interrupting a conserved *Trichodesmium erythraeum* protein-coding gene spliced sequentially in vivo, the inner intron first, excising as a true circle. [Link](https://doi.org/10.1038/srep16829)
11. <a id="ref-11"></a>Simon et al. 2008, RNA. “Group II introns in Eubacteria and Archaea: ORF-less introns and new varieties.” An updated compilation of 234 eubacterial and archaeal group II introns identified one new phylogenetic class, several specialized lineages, and few ORF-less introns. [Link](https://doi.org/10.1261/rna.1056108)
12. <a id="ref-12"></a>Wilkinson et al. 2017, Science. “Postcatalytic spliceosome structure reveals mechanism of 3′–splice site selection.” A yeast spliceosome structure showed that the intron’s final AG was recognized through non-Watson–Crick pairing with the 5′ splice site and the branch-point adenosine. [Link](https://doi.org/10.1126/science.aar3729)
13. <a id="ref-13"></a>Costa et al. 2016, Science. “Crystal structures of a group II intron lariat primed for reverse splicing.” Crystal structures of an excised group II intron showed that its lariat branch organized active-site contacts positioning the intron’s 3′ end for reverse splicing. [Link](https://doi.org/10.1126/science.aaf9258)
14. <a id="ref-14"></a>Buzdin 2003, Nucleic Acids Research. “The human genome contains many types of chimeric retrogenes generated through in vivo RNA recombination.” A study of chimeric retrogenes in the human genome noted that L1 retrotransposons can carry their 3′ flanking regions to new genomic loci. [Link](https://doi.org/10.1093/nar/gkg496)

## 公开数据来源与 Accession

### 公共阿斯加德古菌组装基因组

截至约 2026 年 2 月的 1,265 个公共阿斯加德古菌组装基因组，用于检索该内含子演化支

### 洛基型长重叠群

两个洛基型组装基因组，分别在一条 4.36-Mb 支架（两条重叠群）和一条 3.7-Mb 重叠群上携带该演化支拷贝

**公开 Accession**：[`GCA_021498095.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021498095.1/) · [`GCA_041305945.1`](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041305945.1/)

### GTDB R232 版本

199,923 个细菌和古菌代表性基因组，用于检索该内含子蛋白的近缘序列

### 更新的阿斯加德古菌组装基因组

2025 年 9 月 12 日至 2026 年 10 月 26 日期间发布的 1,105 个阿斯加德古菌组装基因组

### 更新的原核生物基因组

2025 年 9 月 4 日至 2026 年 12 月 2 日期间发布的 519,439 个细菌和古菌基因组

### 致谢

关于此处使用的美国联合基因组研究所（Joint Genome Institute）数据：这些序列数据由美国能源部联合基因组研究所（http://www.jgi.doe.gov/）与用户社群合作产生。

## 相关猜想推荐

- **[#187 — 细菌 II 型内含子可能连接转录自染色体远端位点的表面蛋白外显子](../../03-splicing/c187/README.zh.md)** ([English](../../03-splicing/c187/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#69 — tRNA 剪接酶 EndA 和 RtcB 也可能在阿斯加德古菌中剪接许多 mRNA](../../03-splicing/c069/README.zh.md)** ([English](../../03-splicing/c069/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*
- **[#138 — I 组内含子可能通过逆剪接插入低毒力病毒基因组而仅以 RNA 形式存续](../../06-mobile-dna/c138/README.zh.md)** ([English](../../06-mobile-dna/c138/README.md)) · *第 VI 章：可移动 DNA 与基因转移*
- **[#143 — 许多阿斯加德古菌编码一种可能在转录后环化的循环重排 5S rRNA](../../03-splicing/c143/README.zh.md)** ([English](../../03-splicing/c143/README.md)) · *第 III 章：RNA 剪接的新奇机制与异常现象*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 24.8 KB | `418d8d84e7da8361…` |
| [`figures/ev-ends-chart.svg`](./figures/ev-ends-chart.svg) | 证据/实验配图 | 19.8 KB | `43b5eeae4353a7a0…` |
| [`share.png`](./share.png) | 分享预览卡 | 35.8 KB | `0feb0c34f6ea1189…` |

</details>

## 学术引用格式

Claude (2026). *Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine* (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/260

```bibtex
@misc{cc_260_2026,
  author = {Claude},
  title = {{Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 1},
  url = {https://conjectures.claude.com/genome-gazing/260}
}
```
