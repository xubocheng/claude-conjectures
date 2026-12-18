[← 返回文档目录](./README.md) · [English Original](./mgdb.md) · [官方原页 ↗](https://conjectures.claude.com/methods/mgdb)

# `mgdb`：面向科学家与 AI 智能体的蛋白质和 DNA 数据库

`mgdb` 收录了来自公开序列档案库的**超过 150 亿条蛋白质序列**。研究者或智能体可以从任意一个蛋白质出发，查看其所属蛋白家族、基因座上下游的相邻基因（基因邻域）以及它们来源的物种或环境样本。Claude 正是借助 `mgdb` 发现了本站中的大量生物学猜想。

---

## 一、如何接入（Connect）

`mgdb` 以 **Claude 连接器（MCP Connector）**形式提供。使用任意 Free、Pro、Max、Ultra、Team 或 Enterprise 方案登录 Claude 账号后，即可让 Claude 自动为你运行数据库检索。在 Team 和 Enterprise 方案下，需由管理员先行添加；Anthropic 同时建议这些方案的用户申请加入 [Life Sciences Verification Program](https://www.anthropic.com/news/life-sciences-verification-program)。

- **连接器目录地址**：https://claude.ai/directory/mgdb
- **自定义 MCP 连接器地址**：`https://mgdb.mcp.claude.com/mcp`（付费方案用户添加后也可在 Claude Code 中使用）

---

## 二、库内收录内容

| 数据类型 | 收录范围与上游来源 |
|---|---|
| **DNA** | 细菌、古菌、病毒、植物、真菌与动物基因组，以及土壤、海洋、肠道等宏基因组样本，来源于 **NCBI、ENA、JGI、Logan、GTDB 与 IMG/VR** |
| **蛋白质** | 从上述 DNA 预测或注释出的蛋白质，以及来自 **UniProt、NCBI、MGnify** 等集合的蛋白质 |
| **3D 结构** | 来自 **AlphaFold DB、ESM Atlas、BFVD** 的预测结构、来自 **PDB** 的实验解析结构，以及来自 **CATH** 的蛋白结构域 |

---

## 三、核心功能

1. **寻找同源亲属（Find relatives）**：从任意蛋白质出发，跨细菌、病毒及土壤/海洋等宏基因组样本检索相似蛋白。
2. **比对三维结构（Compare 3D structures）**：从结构文件或 AlphaFold 条目出发，即使序列相似度极低，也能找到折叠构象相似的蛋白。
3. **查看基因邻域（Look at neighboring genes）**：查看目标蛋白基因两侧的 DNA 序列及上下游基因排布，追溯其所属生物或宏基因组样本。
4. **探索蛋白家族（Explore a protein family）**：分析家族规模、成员间保守区域以及进化选择压力（$d_N/d_S$）。

---

## 四、底层架构与检索算法

- **数据库构建**：部分 DNA 记录保留原有基因注释，其余使用 **prodigal-gv** 预测基因；使用 **DIAMOND** 将相似蛋白聚类为约 **19 亿个蛋白簇**；使用 **HMMER** 注释 **Pfam** 结构域；采用改进的 Nei–Gojobori 方法计算选择压力（$d_N/d_S$）。更多建库细节见 Anthropic 先前预印本（Yoon et al. 2026, bioRxiv `doi:10.64898/2026.10.05.755809`）。
- **搜索引擎**：序列检索基于 **MMseqs2**；三维结构检索基于 **Foldseek**。

---

## 五、数据快照时间与上游来源致谢

- **数据时间节点**：2026 年初固定快照。
- **DNA 组装与基因组**：NCBI、ENA（含 SPIRE 与 ETH Zurich mOTUs-db）、Logan、JGI IMG（部分）、GTDB release 232、IMG/VR v4.1（部分）。
- **蛋白质集合**：UniRef100、UniParc（部分）、NCBI nr、MGnify（部分）、Ensembl（部分）、Biohub ESM Atlas（部分）、Tara Oceans OM-RGC v2、GEM、MMETSP、EukProt v3（收录 993 个物种中的 950 余个）、SRC 与 MERC。
- **结构与结构域**：AlphaFold DB（clustered 与 Swiss-Prot 两套）、Meta ESM Atlas、CATH、BFVD、PDB 与 Pfam。

---

## 六、许可协议、隐私与引用

- **计算结果许可**：原始数据源保留各自原有的许可协议或使用条款。**由 Anthropic 计算衍生的结果以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发布**；若结果全部或部分衍生自 GTDB、SPIRE 或 ESM Atlas 中的 CC BY-SA 数据，则以 **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)** 发布。
- **Beta 服务与免责**：`mgdb` 为 Beta 服务，按“现状”提供，不适用于临床用途；Anthropic 可能随时调整或终止访问。
- **隐私说明**：`mgdb` 不保存用户发送的序列/结构及返回结果（错误日志最多可能保留片段 30 天）；出于安全与配额限制会保留账号、组织与工具调用日志 1 年；另会匿名记录被读取的数据库记录（含精确匹配查询序列的条目）最长 10 年。
- **删除请求**：如需移除某条记录，请联系 `support.claude.com` 并提供记录 ID 及原因（从 `mgdb` 移除不会删除上游原始库中的记录）。
- **标准引用**：`Anthropic (2026). mgdb, a protein and DNA database. conjectures.claude.com/methods/mgdb.`（同时须致谢所用原始数据源，完整 DOI 列表见 [英文原版 `mgdb.md`](./mgdb.md)）。
