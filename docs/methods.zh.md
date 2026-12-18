[← 返回文档目录](./README.md) · [English Original](./methods.md) · [官方原页 ↗](https://conjectures.claude.com/methods)

# 方法论与配套工具总览

## 核心方法论论文

- **2026 年 12 月** — *Scaling agentic discovery reveals anomalous biological phenomena*
  - [中文深度导读](./paper-summary.zh.md)
  - [本地 53 页官方 PDF 原文](../paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf)
  - [Anthropic 官方文档链接 ↗](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)

## 配套开放工具

### 1. [`mgdb`](./mgdb.zh.md) · Claude MCP 数据库连接器

整合来自全球公开序列库（NCBI、ENA、JGI、Logan、GTDB、UniProt、IMG/VR 等）的**超过 150 亿条蛋白质与 DNA 序列**。输入一条蛋白或结构，即可快速检索其同源家族、基因组邻域（相邻基因）及来源环境/样本。

- **MCP 接入地址**：`https://mgdb.mcp.claude.com/mcp`
- **中文完整文档**：[`mgdb.zh.md`](./mgdb.zh.md)（英文原版：[`mgdb.md`](./mgdb.md)）
- **官方页面**：https://conjectures.claude.com/methods/mgdb

### 2. [`VIA-align`](./via-align.zh.md) · 开源高速蛋白结构比对命令行工具

一款由 AI 智能体参与开发的高速蛋白质三维结构搜索与比对工具（Apache 2.0 开源）。在大规模结构库中可高效识别仅共享单个结构域的远缘同源蛋白，单对 CPU 耗时较 DALI 快约 **380 倍**。Anthropic 使用它在 **227 万个蛋白结构**之间完成了 **2.6 万亿次**全对全比对。

- **GitHub 开源仓库（Apache 2.0）**：https://github.com/anthropics/via-align
- **中文完整文档**：[`via-align.zh.md`](./via-align.zh.md)（英文原版：[`via-align.md`](./via-align.md)）
- **官方页面**：https://conjectures.claude.com/methods/via-align
