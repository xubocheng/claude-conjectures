[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 VII 章：细胞复杂性的起源](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗](https://conjectures.claude.com/genome-gazing/32)

# 已验证发现 #32：大肠杆菌（<i>Escherichia coli</i>）的第二种 β-半乳糖苷酶 Ebg 的天然底物可能是源自胶原蛋白的半乳糖基羟赖氨酸

<sub>英文原题：The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen</sub>

> **Ebg 的一种候选底物** — 基因上下文与预测蛋白结构指向一条三步代谢途径：YgjK 切除葡萄糖，YgjI 转运导入剩余化合物，随后 Ebg 释放半乳糖。

**快速导航**：[成立意义](#成立意义) · [摘要](#摘要) · [概览主图](#概览主图) · [计算证据](#计算证据) · [实验验证](#实验验证) · [后续研究方向](#潜在后续研究方向) · [公开数据源](#公开数据来源与-accession) · [参考文献](#参考文献)

| 项目 | 内容 |
|---|---|
| **编号与状态** | `#32`（`c032`） · 已获实验验证（Finding） |
| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 VII 章：细胞复杂性的起源（Origins of cellular complexity） |
| **版本与发布时间** | `v4`（首次发布 `2026-12-17`, 页面更新 `2026-12-17`） |
| **涉及生物类群** | 细菌 (Bacteria) |
| **研究主题** | 酶与代谢 |
| **数据模态** | 微生物, 蛋白质, 代谢, 三维结构, 基因组 |
| **使用工具** | — |
| **内容规模** | 1 组计算证据 · 2 张正文配图 · 1 个数据来源（0 条 Accession） · 12 篇参考文献 |
| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |

<sub>**英文原站关键词**：Enzymes · Rare amino acids · Microbiology · Biochemistry · β-galactosidase · collagen glycans · enzyme substrate · Escherichia coli K-12</sub>

## 验证进展与结果

**已获实验支持** 由 Anthropic 于 2026 年 12 月完成实验验证

纯化的 Ebg 可裂解 Gal-Hyl。

![纯化酶与 Gal-Hyl 反应的薄层色谱图。](figures/paper-2b.png)

## 成立意义

除 LacZ 外，大肠杆菌（<i>Escherichia coli</i>）还拥有第二种 β-半乳糖苷酶 Ebg；人们已在实验室中对其进行定向进化以使其能够消化乳糖。然而，Ebg 的天然底物一直未被确定。一种可能的底物是半乳糖基羟赖氨酸（galactosyl-hydroxylysine），这是一种源自胶原蛋白的糖基化氨基酸。如果这一猜想成立，相邻基因编码的两种蛋白将协同生成该化合物并将其转运导入细胞质，随后由 Ebg 将其裂解。由此，部分细菌便具备了分解动物连接于胶原蛋白上的聚糖的能力。

## 摘要

Ebg 最初是在以乳糖（LacZ 的底物，图 1a）为筛选压力的条件下发现的 <sup>[[1]](#ref-1)</sup>，但野生型 Ebg 对乳糖几乎没有催化活性 <sup>[[2]](#ref-2)</sup>。揭示 Ebg 功能的一条线索来自葡萄糖苷酶 YgjK <sup>[[3]](#ref-3)</sup>——其编码基因位于附近，且被认为可作用于含有葡萄糖基-半乳糖（glucosyl-galactose）的糖类 <sup>[[4]](#ref-4)</sup>。胶原蛋白的羟赖氨酸残基上携带这种二糖，此前已有研究提出 YgjK 可与邻近的 β-半乳糖苷酶协同降解此类聚糖 <sup>[[5]](#ref-5)</sup>。通过切除葡萄糖，YgjK 会生成半乳糖基羟赖氨酸（Gal-Hyl）。一项针对 <i>E. coli</i> K-12 邻近基因与预测蛋白结构的新分析将这一产物指向了 Ebg 的候选底物。<i>ebg</i> 基因座紧邻 YgjK 的编码基因，除编码 Ebg 的两个亚基外，还编码一个预测的转运蛋白 YgjI <sup>[[6]](#ref-6)</sup>（图 1b）。由于 YgjK 被预测定位于周质空间，它会在细胞质外生成 Gal-Hyl；随后 YgjI 将该化合物转运进入胞内，使其进入 Ebg 的作用范围（图 1c）。因此，Ebg 可能将源自胶原蛋白的 Gal-Hyl 裂解为半乳糖和羟赖氨酸。

## 概览主图

![两行对齐的示意图对比了 LacZ 裂解乳糖与假说中 Ebg 裂解源自胶原蛋白的半乳糖基羟赖氨酸的过程；下方为 ebg 基因及其相邻基因 ygjI、ygjJ 和 ygjK 的基因图谱，以及一条从周质空间中的 YgjK 经 YgjI 通向细胞质中 Ebg 的虚线路径。](figure.svg)

<i>Escherichia coli</i> 的 β-半乳糖苷酶 Ebg 可能裂解源自胶原蛋白的半乳糖基羟赖氨酸（Gal-Hyl）。(a) β-半乳糖苷酶 LacZ 能够分解乳糖，而 Ebg 几乎不裂解乳糖。在假说步骤（虚线）中，葡萄糖苷酶 YgjK 从胶原聚糖上切除葡萄糖（Glc），留下 Gal-Hyl，随后由 Ebg 将其裂解。(b) 在 <i>E. coli</i> K-12 中，编码 Ebg 两个亚基及其阻遏蛋白的基因位于编码预测透性酶（YgjI）和 YgjK 的基因附近。各基因按比例绘制。(c) 在假说路径中，YgjK 于周质空间发挥作用，YgjI 将 Gal-Hyl 转运导入胞内，最终由 Ebg 在细胞质中将其裂解。

## 计算证据

### 证据 1：<i>E. coli</i> K-12 中的邻近基因与预测蛋白结构指向源自胶原蛋白的半乳糖基羟赖氨酸（Gal-Hyl）为 Ebg 的候选底物。

<i>ebg</i> 基因座编码 Ebg 的两个亚基（EbgA 和 EbgC）、一个阻遏蛋白（EbgR）以及一个推测的透性酶（YgjI，又称 EbgB），根据序列预测其为一种转运蛋白 <sup>[[6]](#ref-6)</sup>（图 1b）。<i>ebg</i> 基因座与胶原蛋白之间的关联来自附近编码 YgjK 的基因；YgjK 是一种结构已得到解析的糖苷水解酶 63 家族葡萄糖苷酶 <sup>[[3]](#ref-3),[[7]](#ref-7)</sup>。YgjK 的糖基合成酶突变体（E727A）能够将葡萄糖连接到单糖上而非将其切除，该突变体以半乳糖为受体时产率最高，提示 YgjK 的天然底物含有由此生成的二糖——2-O-α-葡萄糖基-半乳糖（2-O-α-glucosyl-galactose）<sup>[[4]](#ref-4)</sup>。胶原蛋白的羟赖氨酸残基上携带相同的二糖，且一篇 2014 年的博士论文曾提出 YgjK 与邻近的 β-半乳糖苷酶共同降解此类聚糖 <sup>[[5]](#ref-5)</sup>。然而，该论文既未阐明 Ebg 裂解何种底物，也未明确 Ebg 与 YgjK 之间的关系。如今，邻近基因与预测蛋白结构表明这两种酶依次发挥作用：被预测定位于周质空间的 YgjK 首先从连接于羟赖氨酸的二糖上切除葡萄糖，留下 Gal-Hyl（图 1c）；随后 YgjI 将 Gal-Hyl 转运至细胞质中，由 Ebg 将其分解为半乳糖和羟赖氨酸。这三种蛋白共同构成了一条摄取并分解胶原蛋白糖基化羟赖氨酸的途径。

> **局限性与注意事项（Limitations）**：邻近基因关系和预测结构并不能直接证明蛋白功能。所提出的途径会释放羟赖氨酸，但在编码 Ebg 支系（Ebg-clade）酶的基因组中，已知的羟赖氨酸降解途径出现频率（0.9%）反而低于对照基因组（5.9%）。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **数据（Data）**：<i>E. coli</i> K-12 基因组；预测蛋白结构
- **输入（Inputs）**：该分析使用了 <i>E. coli</i> K-12 基因组中一段经注释的 4-kb 区域及其侧翼 DNA、所编码的蛋白质及其预测结构，以及已发表的 YgjK 相关研究 <sup>[[3]](#ref-3),[[4]](#ref-4)</sup>。
- **方法（Method）**：结合已发表的 YgjK 研究成果，对邻近基因及预测蛋白结构进行综合解析，以推断候选底物。在比较不同基因组中的羟赖氨酸分解途径时，各属（genera）采用等权重处理。
- **输出（Outputs）**：该分析提供了该基因座的按比例基因图谱、Ebg 的一种候选底物，以及一条假定的摄取与分解步骤序列。

</details>

## 实验验证

### 实验证据

在 10 mM 浓度下，Gal-Hyl 可被纯化的 Ebg 部分裂解，支持了 Gal-Hyl 是 Ebg 底物的假说。相关实验详见技术论文 <sup>[[8]](#ref-8)</sup>。

### 纯化蛋白的新测定实验表明 Gal-Hyl 由 Ebg 本身裂解。

将纯化的 EbgA–EbgC 复合物（EbgAC）与 10 mM Gal-Hyl 共孵育。在 5 min 内，约 20–33% 的 Gal-Hyl 转化为与半乳糖和羟赖氨酸共迁移的产物，但至 18 h 时仅有 25–40% 被裂解（图 2）。单独使用 EbgA 时，在任何时间点均未产生明显产物。18 h 后，无酶对照组未检测到产物；当 EbgAC 的推测亲核催化残基发生突变（E512Q）时，仅检测到痕量产物。使用纯化 LacZ 孵育 18 h 后可观察到微弱斑点，其强度约为 EbgAC 反应 5 min 时斑点的三分之一。这些结果与 Gal-Hyl 在 Ebg 活性位点处发生裂解的推断一致。

![纯化酶与 Gal-Hyl 反应的薄层色谱图。](figures/paper-2b.png)

纯化酶与 Gal-Hyl 反应的薄层色谱图。Std，标准品；Mut，EbgA E512Q + EbgC；–，无酶对照。各反应体系均将 0.67 µM 酶与 10 mM Gal-Hyl 于 37 °C 共孵育，每种条件单次反应。改编自技术论文 <sup>[[8]](#ref-8)</sup>。

> **局限性与注意事项（Limitations）**：在高底物浓度下观察到的裂解活性并不足以确立 Gal-Hyl 就是 Ebg 的天然底物。上述结果基于一次未做重复的实验，该实验缺乏零时间点（time-zero）样本，且仅通过共迁移和染色对产物进行鉴定。

<details>
<summary><strong>技术细节（数据来源 / 输入 / 分析方法 / 输出）</strong></summary>

- **输入（Inputs）**：测试了纯化的 EbgAC、其 E512Q 突变体、单独的 EbgA 以及 LacZ 对 Gal-Hyl（10 mM）的作用。半乳糖和羟赖氨酸（各 10 mM）用作标准品。
- **方法（Method）**：将 Gal-Hyl 于 37 °C 下与 EbgAC（0.67 µM）或 EbgA 共孵育 5 min、2 h 和 18 h，或与 E512Q、LacZ 或无酶对照共孵育 18 h；取 1-µL 样品进行薄层色谱分离，并分别用苔黑酚（orcinol）或茚三酮（ninhydrin）染色（照片仅进行了摆正与裁剪）。
- **输出（Outputs）**：实验获得了各 Gal-Hyl 反应体系的色谱斑点图谱，并对 EbgAC 所裂解的底物比例作出了粗略估算。

</details>

## 潜在后续研究方向

<i>若 Escherichia coli 的 β-半乳糖苷酶 Ebg 能够裂解源自胶原蛋白的半乳糖基羟赖氨酸……</i>

1. **使 Ebg 适应乳糖的经典突变是否会削弱其裂解半乳糖基羟赖氨酸的能力？** Ebg 是酶获得新功能的教科书级范例，然而这种演化对其原有功能所造成的代价尚不清楚。在 <i>E. coli</i> 中，单个突变即可使 Ebg 有效裂解乳糖 <sup>[[9]](#ref-9)</sup>，其机制可能是重塑结合口袋以容纳乳糖中不带电荷的葡萄糖基，而非羟赖氨酸。在动物蛋白酶胰蛋白酶（trypsin）中，去除用于识别赖氨酸的负电荷会增强其对多种不带电残基的裂解活性，但几乎完全丧失了天然活性 <sup>[[10]](#ref-10)</sup>。类似的陡峭功能权衡（trade-off）或许可以解释为什么 <i>E. coli</i> 同时保留了 Ebg 和 LacZ。
2. **当其他细菌在受损肠道中消化胶原蛋白时，Ebg 是否使 <i>E. coli</i> 得以清除利用其中的糖类？** 组织损伤可能会从肠壁释放营养物质，从而改变得以大量增殖的细菌种类。在发生炎症的小鼠肠道中，部分由普通拟杆菌（<i>Bacteroides vulgatus</i>）游离出来的宿主糖类唾液酸促进了 <i>E. coli</i> 的过度生长 <sup>[[11]](#ref-11)</sup>。大鼠肠道发生渗漏的手术伤口中存在能降解胶原蛋白的粪肠球菌（<i>Enterococcus faecalis</i>）<sup>[[12]](#ref-12)</sup>，其同样可能通过协助从暴露的基底膜胶原中释放糖基化羟赖氨酸而为 <i>E. coli</i> 提供营养。解答这一问题将有助于揭示细菌是否会共享同一种宿主蛋白——部分细菌摄取其氨基酸，而另一些细菌摄取其糖类。

## 参考文献

<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>

1. <a id="ref-1"></a>Campbell et al. 1973, Proceedings of the National Academy of Sciences. “Evolution of a Second Gene for β-Galactosidase in *Escherichia coli*.” Selection of *lacZ*-deleted *E. coli* K-12 on lactose yielded a distinct beta-galactosidase encoded by *ebg* at 59 min, apparently evolved from a gene not involved in lactose use. [Link](https://doi.org/10.1073/pnas.70.6.1841)
2. <a id="ref-2"></a>Hartl and Hall 1974, Nature. “Second naturally occurring β-galactosidase in *E. coli*.” *E. coli* K-12 has a second β-galactosidase that has virtually no activity toward lactose but whose synthesis is induced by lactose. [Link](https://doi.org/10.1038/248152a0)
3. <a id="ref-3"></a>Kurakata et al. 2008, Journal of Molecular Biology. “Structural Insights into the Substrate Specificity and Function of *Escherichia coli* K12 YgjK, a Glucosidase Belonging to the Glycoside Hydrolase Family 63.” The study examined the structure, substrate specificity, and function of *Escherichia coli* K-12 YgjK, a glucosidase in glycoside hydrolase family 63. [Link](https://doi.org/10.1016/j.jmb.2008.05.061)
4. <a id="ref-4"></a>Miyazaki et al. 2013, FEBS Journal. “Structure of a bacterial glycoside hydrolase family 63 enzyme in complex with its glycosynthase product, and insights into the substrate specificity.” A glycosynthase mutant (E727A) of *Escherichia coli* YgjK made the most product with galactose as acceptor, forming 2-O-α-glucosyl-galactose, suggesting that sugars containing this disaccharide are its likely natural substrates. [Link](https://doi.org/10.1111/febs.12424)
5. <a id="ref-5"></a>Miyazaki 2014, doctoral thesis, Tokyo University of Agriculture and Technology. Proposed that *E. coli* may use YgjK and neighboring β-galactosidases to degrade collagen-derived sugars, leaving the substrate of EbgA open. [Link](https://tuat.repo.nii.ac.jp/record/1189/files/201403MiyazakiTakatsugu_F.pdf)
6. <a id="ref-6"></a>Hall and Malik 1998, Molecular Biology and Evolution. “Determining the evolutionary potential of a gene.” Ebg belongs to an ancient clade of β-galactosidases that diverged from LacZ over 2 billion years ago, and YgjI (EbgB), of unknown function, was predicted from its sequence to be a transport protein. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a026004)
7. <a id="ref-7"></a>Miyazaki et al. 2016, Journal of Structural Biology. “Crystal structure of the enzyme-product complex reveals sugar ring distortion during catalysis by family 63 inverting α-glycosidase.” This study determined an enzyme–product complex crystal structure of a family 63 inverting α-glycosidase, revealing sugar ring distortion during catalysis. [Link](https://doi.org/10.1016/j.jsb.2016.09.015)
8. <a id="ref-8"></a>Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
9. <a id="ref-9"></a>Hall 1981, Biochemistry. “Changes in the substrate specificities of an enzyme during directed evolution of new functions.” Single *ebgA* mutations let *E. coli* Ebg hydrolyze lactose or lactulose effectively, and gains on selected substrates often came with decreased specificity for related ones. [Link](https://doi.org/10.1021/bi00517a015)
10. <a id="ref-10"></a>Gráf et al. 1988, Proceedings of the National Academy of Sciences. “Electrostatic complementarity within the substrate-binding pocket of trypsin.” Replacing the binding-pocket aspartate of recombinant trypsin with serine lowered activity on lysyl and arginyl substrates about 100,000-fold and raised it 10- to 50-fold on chymotrypsin-type substrates. [Link](https://doi.org/10.1073/pnas.85.14.4961)
11. <a id="ref-11"></a>Huang et al. 2015, Nature Communications. “Sialic acid catabolism drives intestinal inflammation and microbial dysbiosis in mice.” In mice with colitis, sialidase activity from *B. vulgatus*, among other sources, released sialic acid from intestinal tissue, which promoted *E. coli* outgrowth. [Link](https://doi.org/10.1038/ncomms9141)
12. <a id="ref-12"></a>Shogan et al. 2015, Science Translational Medicine. “Collagen degradation and MMP9 activation by Enterococcus faecalis contribute to intestinal anastomotic leak.” In rats, leaking intestinal anastomoses (surgical reconnections) were colonized by *E. faecalis* strains with increased ability to degrade collagen and to activate the host protease MMP9. [Link](https://doi.org/10.1126/scitranslmed.3010658)

## 公开数据来源与 Accession

### <i>E. coli</i> K-12 基因组

<i>Escherichia coli</i> K-12 MG1655 的经注释参考基因组（RefSeq NC_000913.3），包含 <i>ebg</i> 基因座（<i>ebgA</i>，b3076，3,222,633–3,225,725）及 <i>ygjK</i>（b3080，3,228,888–3,231,239）

## 利益披露

> 已就本猜想提交相关专利申请。

## 相关猜想推荐

- **[#139 — 仅在动物中描述过的 EGF 重复序列木糖延伸型 O-葡萄糖基化可能也存在于酸杆菌中](../../07-cellular-complexity/c139/README.zh.md)** ([English](../../07-cellular-complexity/c139/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#275 — 部分细菌可能利用 U32 蛋白绕过甾醇合成中需要 O₂ 的步骤](../../07-cellular-complexity/c275/README.zh.md)** ([English](../../07-cellular-complexity/c275/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#13 — 部分细菌可能直接摄取而非自行合成其 [FeFe]-氢化酶的双铁辅因子](../../07-cellular-complexity/c013/README.zh.md)** ([English](../../07-cellular-complexity/c013/README.md)) · *第 VII 章：细胞复杂性的起源*
- **[#163 — 将亚精胺连接至小肽的细菌连接酶也可能修饰相邻基因编码的蛋白质](../../07-cellular-complexity/c163/README.zh.md)** ([English](../../07-cellular-complexity/c163/README.md)) · *第 VII 章：细胞复杂性的起源*

## 本地文件（SHA-256 已校验）

<details>
<summary><strong>展开查看本猜想全部 3 个已校验配图与文件</strong></summary>

| 文件 | 类型 | 大小 | SHA-256 |
|---|---|---:|---|
| [`figure.svg`](./figure.svg) | 概览主图 | 46.5 KB | `7529b93643b7bc86…` |
| [`figures/paper-2b.png`](./figures/paper-2b.png) | 证据/实验配图 | 1.01 MB | `5214b68ab788a8e9…` |
| [`share.png`](./share.png) | 分享预览卡 | 38.9 KB | `44a7d318c7d34def…` |

</details>

## 学术引用格式

Claude (2026). *The natural substrate of Escherichia coli’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen* (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/32

```bibtex
@misc{cc_32_2026,
  author = {Claude},
  title = {{The natural substrate of Escherichia coli’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen}},
  howpublished = {Claude Conjectures, Anthropic},
  year = {2026},
  note = {Version 4},
  url = {https://conjectures.claude.com/genome-gazing/32}
}
```
