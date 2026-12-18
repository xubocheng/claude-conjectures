#!/usr/bin/env python3
"""
Build the complete, readability-cleaned, bilingual (Chinese + English)
Claude Conjectures archive, chapter guides, master Chinese catalog,
rich Chinese-first README, and analysis-ready datasets (CSV / JSONL / Parquet)
from the verified local mirror of https://conjectures.claude.com.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

BASE_URL = "https://conjectures.claude.com"
REPO_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_DIR / "raw"
CONJ_ROOT = REPO_DIR / "conjectures"
DATASETS_DIR = REPO_DIR / "datasets"
TRANSLATIONS_JSONL = DATASETS_DIR / "translations_zh.jsonl"

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}

CHAPTER_ZH = {
    "genetic-codes": {
        "title_zh": "新核苷酸与非常规遗传密码",
        "intro_zh": (
            "本章聚焦打破经典三联体标准密码表与常规碱基配对的极端分子现象：涵盖可能编码第 23 种遗传氨基酸（高半胱氨酸磺酸/半胱氨酸磺酸）的土壤细菌、"
            "疑似读取 2 碱基 / 4 碱基 / 5 碱基乃至 8–16 碱基超长密码子的病毒与线粒体 tRNA、拆分同义密码子含义的真菌/无脊椎动物线粒体密码，"
            "以及携带未知修饰碱基或仅修饰单条 DNA 链的噬菌体与藻类基因组。"
        ),
    },
    "gene-editors": {
        "title_zh": "自然界的基因编辑器",
        "intro_zh": (
            "本章收录全库数量最多（60 篇）的核酸酶、重组酶与可编程基因编辑候选系统，其中包含 **2 项已获湿实验证实的 Finding**："
            "利用两个 5-nt 短 RNA 向导切割 8-bp 靶位点的噬菌体核酸酶家族 **FRIDGE（#31）**，以及造礁石珊瑚中具催化活性的细菌样限制酶 **Eco29kI 同源物（#33）**。"
            "此外还涵盖 *Wolbachia* 宿主碱基编辑器（#37）、非典型 CRISPR/TIGR-Tas/IS110/TnpB 变体、反义 RNA 引导核酸酶及全新核酸靶向系统。"
        ),
    },
    "splicing": {
        "title_zh": "RNA 剪接的新奇机制与异常现象",
        "intro_zh": (
            "本章探索真核、古菌与细胞器中突破教科书认知的 RNA 剪接与转录后加工机制：包括由数十至数百个 1–2 nt 超短微外显子拼接成完整密码子的有柄纤毛虫（#1）、"
            "跨染色体反式剪接组装蛋白的蜘蛛与鲎（#297）、通过反式剪接为数百个无关蛋白批量装配信号肽的放射虫（#46）、阿斯加德古菌中兼职剪接 mRNA 的 tRNA 剪接酶（#69），"
            "以及大规模 U→G 或非经典位点 RNA 编辑系统。"
        ),
    },
    "central-dogma": {
        "title_zh": "中心法则的延伸与例外",
        "intro_zh": (
            "本章虽然仅有 3 篇猜想，但每一篇都直击分子生物学“DNA → RNA → 蛋白质”中心法则的边界："
            "无独立编码基因、直接由数百条重叠小向导 RNA 模板 3′→5′ 拼接组装而成的海洋动基体线粒体 mRNA（#24）；"
            "人类细胞中遭抗病毒酶 RNase L 切割后竟被重新连接并继续翻译的 mRNA（#26）；"
            "以及海洋浮游生物通过大规模 RNA 编辑将富含终止密码子的绿藻内共生体转录本“修复”为可编码蛋白 mRNA（#40）。"
        ),
    },
    "genome-rearrangement": {
        "title_zh": "基因组重排与染色体生物学",
        "intro_zh": (
            "本章研究染色体架构、程序性 DNA 消除、端粒维护、着丝粒演化与大规模基因组重排机制：包括在体细胞发育过程中精准剪切重组基因片段的纤毛虫与原生生物、"
            "打破经典拓扑规律的新型染色体末端/复制机制、以及在微生物和真核生物中协同演化的 DNA 修复与染色质调控元件。"
        ),
    },
    "mobile-dna": {
        "title_zh": "可移动 DNA 与基因转移",
        "intro_zh": (
            "本章揭示病毒、转座子、质粒、内含肽及跨界水平基因转移塑造生命演化的隐秘力量，包含已获湿实验验证的 **Finding #34**——"
            "分布于至少 10 个动物门 Polinton 转座子 DNA 聚合酶中、可自剪接且可能充当天然基因驱动元件的动物内含肽；"
            "以及论文重点精讲的毛霉目真菌“病毒样环状 DNA 群（Ring Swarms，#39）”——由数百个小型环状 DNA 共同组成、无衣壳却可垂直遗传的全新遗传实体。"
        ),
    },
    "cellular-complexity": {
        "title_zh": "细胞复杂性的起源",
        "intro_zh": (
            "本章追踪细胞器演化、内共生整合、全新代谢通路与真核细胞复杂结构起源的关键线索，包含已获湿实验证实、破解 50 年悬案的 **Finding #32**——"
            "大肠杆菌第二 β-半乳糖苷酶（*ebg* 操纵子）的天然底物正是来源于动物胶原蛋白的半乳糖基羟赖氨酸（Gal-Hyl）；"
            "同时涵盖线粒体/质体蛋白转运、阿斯加德古菌与早期真核进化、以及新型微生物代谢酶系统。"
        ),
    },
    "animals-and-humans": {
        "title_zh": "动物与人类生物学",
        "intro_zh": (
            "本章汇集 21 项聚焦多细胞动物与人类基因组的惊人发现：包括鲨鱼与鳐鱼中表达量高达已知嗅觉受体家族 24–42 倍、长期被遗漏的 **GPR139 样主力嗅觉受体大家族（#22）**、"
            "可能同时缺失 MHC I 类抗原呈递通路与 CD8 杀伤性 T 细胞的蜂鸟免疫系统（#38）、此前未被注释的人类长链非编码 RNA（如 *LINC01278*）内隐蔽开放阅读框与新基因候选，"
            "以及跨脊椎动物与无脊椎动物的感官、免疫与神经生理新机制。"
        ),
    },
}

ORGANISM_ZH = {
    "Bacteria": "细菌",
    "Archaea": "古菌",
    "Phages": "噬菌体",
    "Eukaryotic viruses": "真核病毒",
    "Protists and algae": "原生生物与藻类",
    "Fungi": "真菌",
    "Plants": "植物",
    "Invertebrates": "无脊椎动物",
    "Vertebrates": "脊椎动物",
    "Humans": "人类",
}

TOPIC_ZH = {
    "RNA editing": "RNA 编辑",
    "RNA processing": "RNA 加工",
    "Code and translation": "遗传密码与翻译",
    "Gene regulation": "基因调控",
    "DNA modification": "DNA 修饰",
    "Genome rearrangement": "基因组重排",
    "Chromosome biology": "染色体生物学",
    "RNA-guided systems": "RNA 引导系统",
    "DNA/RNA binding": "DNA/RNA 结合",
    "Mobile elements": "可移动元件",
    "Horizontal transfer": "水平基因转移",
    "Gene evolution": "基因进化",
    "Immunity and defense": "免疫与防御",
    "Organelles and symbiosis": "细胞器与共生",
    "Enzymes and metabolism": "酶与代谢",
    "Protein structure": "蛋白质结构",
    "Signaling and physiology": "信号传导与生理学",
}

MODALITY_ZH = {
    "Animals": "动物",
    "Human biology": "人类生物学",
    "Plants and algae": "植物与藻类",
    "Microbes": "微生物",
    "Evolution": "进化",
    "Genes and RNA": "基因与 RNA",
    "Proteins": "蛋白质",
    "Metabolism": "代谢",
    "Genomes": "基因组",
    "RNA reads": "RNA 测序读段",
    "Protein databases": "蛋白质数据库",
    "Structures": "三维结构",
    "DNA reads": "DNA 测序读段",
    "Mass spectra": "质谱数据",
    "Ribosome profiling": "核糖体谱（Ribo-seq）",
    "Single-cell data": "单细胞数据",
    "Human genetics": "人类遗传学",
}

DB_CAT_ZH = {
    "NCBI/INSDC SRA": "NCBI / INSDC 原始测序读段库（SRA）",
    "NCBI Genome Assembly": "NCBI 基因组组装库（GenBank / RefSeq Assembly）",
    "NCBI BioProject": "NCBI 生物项目库（BioProject）",
    "NCBI Nucleotide/GenBank": "NCBI 核酸序列库（GenBank / Nuccore）",
    "RCSB PDB": "RCSB 蛋白质三维结构数据库（PDB）",
    "UniProt": "UniProt 蛋白质序列与功能数据库",
    "DOE JGI IMG": "美国能源部联合基因组研究所（DOE JGI IMG）",
    "InterPro / Pfam": "EMBL-EBI InterPro / Pfam 蛋白结构域库",
    "NCBI Protein": "NCBI 蛋白质序列库（Protein）",
    "PRIDE / ProteomeXchange": "PRIDE / ProteomeXchange 蛋白质组质谱库",
    "EMBL-EBI ENA": "欧洲核苷酸档案库（EMBL-EBI ENA）",
    "NCBI GEO": "NCBI 基因表达数据库（GEO）",
    "Rfam": "Rfam 非编码 RNA 家族数据库",
    "NCBI PubMed/PMC": "NCBI PubMed / PMC 开放文献补充数据",
    "NCBI Other": "NCBI 其他数据库条目",
    "NCBI BioSample": "NCBI 生物样本元数据（BioSample）",
    "AlphaFold DB": "AlphaFold 蛋白质预测结构数据库",
    "Ensembl": "Ensembl 真核基因组浏览器",
    "DOI / Literature": "文献 DOI 附带数据集",
    "OpenNeuro": "OpenNeuro 神经影像/电生理公开库",
    "MassIVE": "MassIVE 质谱蛋白质组库",
    "NGDC / CNCB": "国家基因组科学数据中心（NGDC / CNCB）",
    "RNAcentral": "RNAcentral 非编码 RNA 综合库",
    "Zenodo": "Zenodo 开放科学数据仓储",
    "Wellcome Sanger Institute": "桑格研究所（Wellcome Sanger NCTC 3000）",
    "GTEx Portal": "GTEx 人类组织基因表达图谱",
    "Cellosaurus": "Cellosaurus 细胞系知识库",
    "Other": "其他公开数据源",
}

ORGANISMS = list(ORGANISM_ZH.keys())
RESEARCH_TOPICS = list(TOPIC_ZH.keys())
BROAD_AND_MODALITIES = list(MODALITY_ZH.keys())
TOOLS = ["mgdb", "via-align"]

ORGANISM_SET = set(ORGANISMS)
TOPIC_SET = set(RESEARCH_TOPICS)
MODALITY_SET = set(BROAD_AND_MODALITIES)
TOOL_SET = set(TOOLS)

BARE_ACCESSION_RE = re.compile(
    r"\b("
    r"PRJ[NED][A-Z]\d+|"
    r"SAM[NED][A-Z]?\d+|"
    r"[SED]R[RPXS]\d+|"
    r"ERZ\d+|"
    r"GS[EM]\d+|"
    r"GPL\d+|"
    r"GC[AF]_\d+(?:\.\d+)?|"
    r"PXD\d+|"
    r"MSV\d+|"
    r"ENS[A-Z]*[GTPE]\d+|"
    r"PF\d{5}|"
    r"RF\d{5}|"
    r"ds\d{6}"
    r")\b"
)

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
MD_IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
MD_TOKEN_SPLIT_RE = re.compile(r"(!?\[[^\]]*\]\([^)]+\))")
CITE_RUN_RE = re.compile(r"(?:\[\d{1,3}\](?:\s{0,2}\[\d{1,3}\])*)(?!\()")
DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s\)\]>\"',;]+)")
CJK_CHAR = r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]"
CJK_STAR_ITALIC_RE = re.compile(r"(?<!\*)\*([A-Za-z][A-Za-z0-9\s\-./']{1,60})\*(?!\*)")


def strip_md_italics(text: str) -> str:
    return re.sub(r"</?i>", "", text).replace("*", "")


def clean_cjk_italics(text: str) -> str:
    """Ensure italic Latin names render cleanly next to CJK punctuation on GitHub."""
    parts = MD_TOKEN_SPLIT_RE.split(text)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        seg = CJK_STAR_ITALIC_RE.sub(r"<i>\1</i>", seg)
        parts[i] = seg
    return "".join(parts)


def linkify_citations(md: str) -> str:
    """Convert inline [1][2] citations in prose into clickable superscript anchors."""
    parts = MD_TOKEN_SPLIT_RE.split(md)
    for i in range(0, len(parts), 2):
        def repl(m: re.Match) -> str:
            nums = re.findall(r"\d+", m.group(0))
            links = ",".join(f"[[{n}]](#ref-{n})" for n in nums)
            return f"<sup>{links}</sup>"
        parts[i] = CITE_RUN_RE.sub(repl, parts[i])
    return "".join(parts)


def bibtex_escape(title: str) -> str:
    plain = strip_md_italics(title)
    plain = re.sub(r"[\\{}]", "", plain)
    plain = re.sub(r"([%&_#$])", r"\\\1", plain)
    plain = re.sub(r"([\^~])", r"\\\1{}", plain)
    return plain


def plural(n: int, singular: str, plural_form: str | None = None) -> str:
    return f"{n} {singular if n == 1 else (plural_form or singular + 's')}"


def format_bytes(n: int) -> str:
    if n >= 1024 * 1024:
        return f"{n / (1024 * 1024):.2f} MB"
    if n >= 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n} B"


def bar_chart(val: int, max_val: int, width: int = 16) -> str:
    if max_val <= 0:
        return ""
    filled = max(1, round((val / max_val) * width)) if val > 0 else 0
    return "█" * filled + "░" * (width - filled)


def classify_url(url: str, accession: str = "") -> tuple[str, str]:
    host = urlparse(url).netloc.lower() if url else ""
    u_low = url.lower()
    if "ncbi.nlm.nih.gov/bioproject" in u_low or accession.startswith(("PRJN", "PRJE", "PRJD")):
        return host or "www.ncbi.nlm.nih.gov", "NCBI BioProject"
    if "ncbi.nlm.nih.gov/sra" in u_low or re.match(r"^[SED]R[RPXS]\d+$", accession):
        return host or "www.ncbi.nlm.nih.gov", "NCBI/INSDC SRA"
    if "ncbi.nlm.nih.gov/datasets/genome" in u_low or "ncbi.nlm.nih.gov/assembly" in u_low or accession.startswith(("GCA_", "GCF_")):
        return host or "www.ncbi.nlm.nih.gov", "NCBI Genome Assembly"
    if "ncbi.nlm.nih.gov/nuccore" in u_low or "ncbi.nlm.nih.gov/nucleotide" in u_low:
        return host, "NCBI Nucleotide/GenBank"
    if "ncbi.nlm.nih.gov/protein" in u_low:
        return host, "NCBI Protein"
    if "ncbi.nlm.nih.gov/geo" in u_low or accession.startswith(("GSE", "GSM", "GPL")):
        return host or "www.ncbi.nlm.nih.gov", "NCBI GEO"
    if "ncbi.nlm.nih.gov/biosample" in u_low or accession.startswith(("SAMN", "SAME", "SAMD")):
        return host or "www.ncbi.nlm.nih.gov", "NCBI BioSample"
    if "pmc.ncbi.nlm.nih.gov" in host or "pubmed.ncbi.nlm.nih.gov" in host:
        return host, "NCBI PubMed/PMC"
    if "ncbi.nlm.nih.gov" in host:
        return host, "NCBI Other"
    if "ebi.ac.uk/pride" in u_low or "proteomexchange.org" in host or accession.startswith("PXD"):
        return host or "www.ebi.ac.uk", "PRIDE / ProteomeXchange"
    if "ebi.ac.uk/ena" in u_low or accession.startswith("ERZ"):
        return host or "www.ebi.ac.uk", "EMBL-EBI ENA"
    if "ebi.ac.uk/interpro" in u_low or accession.startswith("PF"):
        return host or "www.ebi.ac.uk", "InterPro / Pfam"
    if "ebi.ac.uk" in host and "alphafold" in host:
        return host, "AlphaFold DB"
    if "ebi.ac.uk" in host:
        return host, "EMBL-EBI Other"
    if "rcsb.org" in host:
        return host, "RCSB PDB"
    if "uniprot.org" in host:
        return host, "UniProt"
    if "jgi.doe.gov" in host:
        return host, "DOE JGI IMG"
    if "rfam.org" in host or accession.startswith("RF"):
        return host or "rfam.org", "Rfam"
    if "ensembl.org" in host or accession.startswith("ENS"):
        return host or "www.ensembl.org", "Ensembl"
    if "massive.ucsd.edu" in host or accession.startswith("MSV"):
        return host or "massive.ucsd.edu", "MassIVE"
    if "openneuro.org" in host or accession.startswith("ds"):
        return host or "openneuro.org", "OpenNeuro"
    if "rnacentral.org" in host:
        return host, "RNAcentral"
    if "ngdc.cncb.ac.cn" in host:
        return host, "NGDC / CNCB"
    if "cellosaurus.org" in host:
        return host, "Cellosaurus"
    if "gtexportal.org" in host:
        return host, "GTEx Portal"
    if "zenodo.org" in host:
        return host, "Zenodo"
    if "panoramaweb.org" in host:
        return host, "PanoramaWeb"
    if "doi.org" in host:
        return host, "DOI / Literature"
    if "sanger.ac.uk" in host:
        return host, "Wellcome Sanger Institute"
    return host, "Other"


def infer_bare_url(acc: str) -> str:
    if acc.startswith(("PRJN", "PRJE", "PRJD")):
        return f"https://www.ncbi.nlm.nih.gov/bioproject/{acc}"
    if acc.startswith(("SAMN", "SAME", "SAMD")):
        return f"https://www.ncbi.nlm.nih.gov/biosample/{acc}"
    if re.match(r"^[SED]R[RPXS]\d+$", acc):
        return f"https://www.ncbi.nlm.nih.gov/sra/?term={acc}"
    if acc.startswith("ERZ"):
        return f"https://www.ebi.ac.uk/ena/browser/view/{acc}"
    if acc.startswith(("GSE", "GSM", "GPL")):
        return f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={acc}"
    if acc.startswith(("GCA_", "GCF_")):
        return f"https://www.ncbi.nlm.nih.gov/datasets/genome/{acc}/"
    if acc.startswith("PXD"):
        return f"https://www.ebi.ac.uk/pride/archive/projects/{acc}"
    if acc.startswith("MSV"):
        return f"https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession={acc}"
    if acc.startswith("PF"):
        return f"https://www.ebi.ac.uk/interpro/entry/pfam/{acc}/"
    if acc.startswith("RF"):
        return f"https://rfam.org/family/{acc}"
    if acc.startswith("ds"):
        return f"https://openneuro.org/datasets/{acc}"
    return ""


def split_data_block(md: str) -> tuple[str, str]:
    lines = md.splitlines()
    split_idx = len(lines)
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("- [") or s.startswith("|"):
            split_idx = i
            break
    return "\n".join(lines[:split_idx]).strip(), "\n".join(lines[split_idx:]).strip()


def format_cleaned_data_block(intro: str, raw_tail: str, lang: str) -> str:
    """Format data block cleanly: compact pills for <=8 accessions, collapsible <details> for >8."""
    out_parts = []
    if intro.strip():
        txt = clean_cjk_italics(intro.strip()) if lang == "zh" else intro.strip()
        out_parts.append(linkify_citations(txt))

    tail = raw_tail.strip()
    if not tail:
        return "\n\n".join(out_parts)

    # Check if tail is a markdown table
    if tail.startswith("|"):
        table_lines = [ln for ln in tail.splitlines() if ln.strip()]
        if len(table_lines) > 12:
            summary = f"展开完整数据对照表（共 {len(table_lines) - 2} 行）" if lang == "zh" else f"Show full accession table ({len(table_lines) - 2} rows)"
            out_parts.append(f"<details>\n<summary><strong>{summary}</strong></summary>\n\n{tail}\n\n</details>")
        else:
            out_parts.append(tail)
        return "\n\n".join(out_parts)

    # Check if tail is bullet list of accession links
    bullet_links = []
    other_lines = []
    for ln in tail.splitlines():
        s = ln.strip()
        m = re.match(r"^-\s+\[([^\]]+)\]\((https?://[^)\s]+)\)(.*)$", s)
        if m:
            lbl, url, extra = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            pill = f"[`{lbl}`]({url})" + (f" {extra}" if extra else "")
            bullet_links.append(pill)
        elif s:
            other_lines.append(ln)

    if bullet_links and not other_lines:
        if len(bullet_links) <= 8:
            prefix = "**公开 Accession**：" if lang == "zh" else "**Accessions:** "
            out_parts.append(prefix + " · ".join(bullet_links))
        else:
            preview = " · ".join(bullet_links[:6])
            full = " · ".join(bullet_links)
            prefix = f"**公开 Accession（共 {len(bullet_links)} 条）**：" if lang == "zh" else f"**Accessions ({len(bullet_links)} total):** "
            summary = f"展开全部 {len(bullet_links)} 条公开数据 Accession" if lang == "zh" else f"Show all {len(bullet_links)} accessions"
            out_parts.append(f"{prefix}{preview} …")
            out_parts.append(f"<details>\n<summary>{summary}</summary>\n\n{full}\n\n</details>")
    else:
        out_parts.append(tail)

    return "\n\n".join(out_parts)


def format_cleaned_evidence_block(md: str, lang: str) -> str:
    """Clean evidence/validation blocks: superscript citations, Limitations callout, collapsible Tech Details."""
    text = clean_cjk_italics(md.strip()) if lang == "zh" else md.strip()
    paragraphs = re.split(r"\n\s*\n", text)

    main_parts = []
    lim_parts = []
    meta_parts = []

    for p in paragraphs:
        ps = p.strip()
        if not ps:
            continue
        # Detect Limitations paragraph
        if re.match(r"^\*\*(Limitations|局限性)[.。:：]?\*\*\.?\s*", ps):
            body = re.sub(r"^\*\*(Limitations|局限性)[.。:：]?\*\*\.?\s*", "", ps)
            label = "**局限性与注意事项（Limitations）**：" if lang == "zh" else "**Limitations:** "
            lim_parts.append(f"> {label}{linkify_citations(body)}")
        # Detect Data / Inputs / Method / Outputs technical bullets block
        elif re.match(r"^-\s+\*\*(Data|Inputs|Method|Outputs|数据|输入|方法|输出)", ps):
            meta_parts.append(linkify_citations(ps))
        else:
            main_parts.append(linkify_citations(ps))

    out = []
    if main_parts:
        out.append("\n\n".join(main_parts))
    if lim_parts:
        out.append("\n\n".join(lim_parts))
    if meta_parts:
        summary = (
            "技术细节（数据来源 / 输入 / 分析方法 / 输出）"
            if lang == "zh"
            else "Technical Details (Data / Inputs / Method / Outputs)"
        )
        meta_body = "\n\n".join(meta_parts)
        out.append(f"<details>\n<summary><strong>{summary}</strong></summary>\n\n{meta_body}\n\n</details>")
    return "\n\n".join(out)


def parse_references(cid: int, md: str) -> list[dict]:
    refs = []
    lines = md.strip().splitlines()
    current_num = None
    current_buf = []

    def flush():
        nonlocal current_num, current_buf
        if current_num is not None:
            txt = " ".join(x.strip() for x in current_buf if x.strip())
            links = MD_LINK_RE.findall(txt)
            url = links[-1][1] if links else ""
            if not url:
                u_m = re.search(r"https?://[^\s\)\]>\"']+", txt)
                url = u_m.group(0) if u_m else ""
            doi_m = DOI_RE.search(url) or DOI_RE.search(txt)
            doi = doi_m.group(1).rstrip(".)") if doi_m else ""
            refs.append({
                "conjecture_id": cid,
                "ref_number": current_num,
                "citation_text": txt,
                "doi": doi,
                "url": url,
            })
        current_num = None
        current_buf = []

    for line in lines:
        m = re.match(r"^(\d+)\.\s+(.*)$", line.strip())
        if m:
            flush()
            current_num = int(m.group(1))
            current_buf = [m.group(2)]
        elif current_num is not None:
            current_buf.append(line)
    flush()
    return refs


def format_references_md(refs: list[dict]) -> str:
    lines = []
    for r in refs:
        lines.append(f'{r["ref_number"]}. <a id="ref-{r["ref_number"]}"></a>{r["citation_text"]}')
    return "\n".join(lines)


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            out = {}
            for k in fieldnames:
                v = row.get(k, "")
                if isinstance(v, (list, dict)):
                    out[k] = json.dumps(v, ensure_ascii=False)
                elif v is None:
                    out[k] = ""
                else:
                    out[k] = v
            w.writerow(out)


def load_translations() -> dict[int, dict]:
    trans: dict[int, dict] = {}
    if TRANSLATIONS_JSONL.exists():
        with TRANSLATIONS_JSONL.open(encoding="utf-8") as f:
            for ln in f:
                ln = ln.strip()
                if not ln:
                    continue
                obj = json.loads(ln)
                trans[int(obj["id"])] = obj
    return trans


def main() -> None:
    DATASETS_DIR.mkdir(parents=True, exist_ok=True)
    idx = json.loads((RAW_DIR / "index.json").read_text(encoding="utf-8"))
    col = idx["collections"][0]
    col_body = col["body"]
    sections = sorted(col_body["sections"], key=lambda s: s["order"])
    sec_meta = {
        s["id"]: {
            "order": s["order"],
            "roman": ROMAN[s["order"]],
            "slug": f"{s['order']:02d}-{s['id']}",
            "id": s["id"],
            "title": s["title"],
            "title_zh": CHAPTER_ZH[s["id"]]["title_zh"],
            "intro_zh": CHAPTER_ZH[s["id"]]["intro_zh"],
            "artwork": f"site/assets/chapter-{s['order']:02d}-{s['id']}.webp",
        }
        for s in sections
    }

    translations = load_translations()
    print(f"Loaded Chinese translations: {len(translations)} conjectures")

    conjs = idx["conjectures"]
    max_id = max(int(c["id"]) for c in conjs)
    id_width = max(3, len(str(max_id)))

    entry_lookup: dict[str, dict] = {}
    section_entries: dict[str, list[dict]] = defaultdict(list)
    for c in conjs:
        cid = str(c["id"])
        sm = sec_meta[c["section"]]
        c_slug = f"c{int(cid):0{id_width}d}"
        tz = translations.get(int(cid))
        info = {
            "entry": c,
            "cid": int(cid),
            "cid_str": cid,
            "c_slug": c_slug,
            "sec": sm,
            "rel_dir": f"conjectures/{sm['slug']}/{c_slug}",
            "abs_dir": CONJ_ROOT / sm["slug"] / c_slug,
            "official_url": f"{BASE_URL}/{col_body['address']}/{cid}",
            "title_zh": clean_cjk_italics(tz["title_zh"]) if tz else c["title"],
            "card_short_zh": clean_cjk_italics(tz["card_short_zh"]) if tz else c["card"]["short"],
            "card_text_zh": clean_cjk_italics(tz["card_text_zh"]) if tz else c["card"]["text"],
        }
        entry_lookup[cid] = info
        section_entries[c["section"]].append(info)

    conjecture_rows: list[dict] = []
    block_rows: list[dict] = []
    data_source_rows: list[dict] = []
    accession_rows: list[dict] = []
    reference_rows: list[dict] = []
    figure_rows: list[dict] = []
    topic_rows: list[dict] = []
    related_rows: list[dict] = []

    ordered_infos = []
    for s in sections:
        ordered_infos.extend(section_entries[s["id"]])

    zh_built_count = 0

    for catalog_rank, info in enumerate(ordered_infos, 1):
        c = info["entry"]
        cid = info["cid"]
        sm = info["sec"]
        c_dir = info["abs_dir"]
        page = json.loads((c_dir / "page.json").read_text(encoding="utf-8"))
        body = page["body"]
        blocks = body.get("blocks", [])
        files = page.get("files", [])
        tz = translations.get(cid)
        tz_block_map = {b["id"]: b for b in tz.get("blocks", [])} if tz else {}

        # Verify local figure files
        file_records = []
        for f in files:
            fname = f["name"]
            fpath = f["path"]
            local_file = c_dir / fname
            if not local_file.exists():
                raise FileNotFoundError(f"Missing figure file: {local_file}")
            raw_bytes = local_file.read_bytes()
            sha = hashlib.sha256(raw_bytes).hexdigest()
            m_hash = re.search(r"/files/([0-9a-f]{64})-(\d+)/", fpath)
            exp_sha = m_hash.group(1) if m_hash else None
            exp_len = int(m_hash.group(2)) if m_hash else None
            verified = (exp_sha is not None and sha == exp_sha and exp_len == len(raw_bytes))
            if not verified:
                raise ValueError(f"Verification failed for {local_file}")
            kind = "hero_figure" if fname == "figure.svg" else ("share_card" if fname == "share.png" else "evidence_figure")
            rec = {
                "conjecture_id": cid,
                "section_id": sm["id"],
                "file_name": fname,
                "file_kind": kind,
                "local_path": f"{info['rel_dir']}/{fname}",
                "source_url": f"{BASE_URL}/data/{fpath}",
                "bytes": len(raw_bytes),
                "sha256": sha,
                "sha256_verified": verified,
            }
            file_records.append(rec)
            figure_rows.append(rec)

        # Facets
        raw_topics = body.get("topics", c.get("topics", []))
        organisms = [t for t in raw_topics if t in ORGANISM_SET]
        research_topics = [t for t in raw_topics if t in TOPIC_SET]
        modalities = [t for t in raw_topics if t in MODALITY_SET]
        tools_used = [t for t in raw_topics if t in TOOL_SET]
        keywords = [t for t in raw_topics if t not in ORGANISM_SET and t not in TOPIC_SET and t not in MODALITY_SET and t not in TOOL_SET]

        for t in raw_topics:
            ft = "organism" if t in ORGANISM_SET else ("topic" if t in TOPIC_SET else ("modality" if t in MODALITY_SET else ("tool" if t in TOOL_SET else "keyword")))
            topic_rows.append({"conjecture_id": cid, "section_id": sm["id"], "tag": t, "facet_type": ft})

        related_ids = [str(r) for r in body.get("related", [])]
        for rid in related_ids:
            related_rows.append({"source_id": cid, "target_id": int(rid)})

        # Parse blocks
        sig_md = ""
        sum_md = ""
        outcome_md = ""
        outcome_zh_md = ""
        disclosure_md = ""
        ev_count = 0
        val_count = 0
        dat_blocks = []
        conj_refs: list[dict] = []
        conj_acc_count = 0

        for b_idx, b in enumerate(blocks):
            b_id = b.get("id", "")
            lbl = b.get("label", "")
            hd = b.get("heading", "") or ""
            md = b.get("markdown", "") or ""
            inline_figs = [t for t in MD_IMG_RE.findall(md) if not t.startswith("http")]
            ext_urls = re.findall(r"https?://[^\s\)\]>\"']+", md)

            block_rows.append({
                "conjecture_id": cid,
                "section_id": sm["id"],
                "block_index": b_idx,
                "block_id": b_id,
                "label": lbl,
                "heading": hd,
                "markdown": md,
                "char_count": len(md),
                "inline_figures": inline_figs,
                "external_url_count": len(ext_urls),
            })

            if lbl == "significance":
                sig_md = md
            elif lbl == "summary":
                sum_md = md
            elif lbl == "outcome":
                outcome_md = md
                if b_id in tz_block_map:
                    outcome_zh_md = tz_block_map[b_id].get("markdown_zh", "")
            elif lbl == "disclosure":
                disclosure_md = md
            elif lbl == "evidence":
                ev_count += 1
            elif lbl == "validation":
                val_count += 1
            elif lbl == "references":
                parsed_refs = parse_references(cid, md)
                conj_refs.extend(parsed_refs)
                reference_rows.extend(parsed_refs)
            elif lbl == "data":
                dat_blocks.append(b)
                is_ack = (hd.strip().lower() == "acknowledgment")
                linked = MD_LINK_RE.findall(md)
                seen_acc = set()
                block_accs = []
                block_urls = []
                for label_txt, u in linked:
                    acc_clean = label_txt.strip()
                    host, cat = classify_url(u, acc_clean)
                    key = (acc_clean, u)
                    if key not in seen_acc:
                        seen_acc.add(key)
                        block_accs.append(acc_clean)
                        block_urls.append(u)
                        if not is_ack:
                            accession_rows.append({
                                "conjecture_id": cid,
                                "section_id": sm["id"],
                                "data_block_id": b_id,
                                "source_heading": hd,
                                "accession": acc_clean,
                                "database_category": cat,
                                "database_host": host,
                                "url": u,
                                "extraction_method": "hyperlink",
                            })
                            conj_acc_count += 1
                linked_labels_upper = {a.upper() for a in block_accs}
                if not is_ack:
                    for m_acc in BARE_ACCESSION_RE.finditer(md):
                        acc_tok = m_acc.group(1)
                        if acc_tok.upper() not in linked_labels_upper:
                            linked_labels_upper.add(acc_tok.upper())
                            inferred_url = infer_bare_url(acc_tok)
                            host, cat = classify_url(inferred_url, acc_tok)
                            block_accs.append(acc_tok)
                            if inferred_url:
                                block_urls.append(inferred_url)
                            accession_rows.append({
                                "conjecture_id": cid,
                                "section_id": sm["id"],
                                "data_block_id": b_id,
                                "source_heading": hd,
                                "accession": acc_tok,
                                "database_category": cat,
                                "database_host": host,
                                "url": inferred_url,
                                "extraction_method": "table_or_text",
                            })
                            conj_acc_count += 1

                data_source_rows.append({
                    "conjecture_id": cid,
                    "section_id": sm["id"],
                    "conjecture_title": strip_md_italics(body["title"]),
                    "data_block_id": b_id,
                    "source_heading": hd,
                    "is_acknowledgment": is_ack,
                    "markdown": md,
                    "accession_count": len(block_accs) if not is_ack else 0,
                    "accessions": block_accs if not is_ack else [],
                    "urls": block_urls,
                })

        raw_status = c["status"]
        being_tested = bool(c.get("is_work_active")) or ("being tested" in outcome_md.lower())
        if raw_status == "finding":
            display_status = "Experimentally supported finding"
            display_status_zh = "已获实验验证（Finding）"
        elif raw_status == "refuted":
            display_status = "Refuted"
            display_status_zh = "已证伪（Refuted）"
        elif being_tested:
            display_status = "Conjecture (Being tested)"
            display_status_zh = "实验验证中（Being tested）"
        else:
            display_status = "Conjecture"
            display_status_zh = "开放猜想（Conjecture）"

        # Extract testing institution from outcome_md when being tested
        tester_en = ""
        m_tester = re.search(r"\*by\*\s+([^\n]+)", outcome_md)
        if m_tester:
            tester_en = m_tester.group(1).strip()
        elif "Tested by Anthropic" in outcome_md:
            tester_en = "Anthropic"

        non_ack_data_count = sum(1 for b in dat_blocks if (b.get("heading") or "").strip().lower() != "acknowledgment")
        n_figs_non_share = sum(1 for fr in file_records if fr["file_kind"] != "share_card")
        conj_ref_count = len(conj_refs)

        conjecture_rows.append({
            "catalog_rank": catalog_rank,
            "id": cid,
            "slug": info["c_slug"],
            "status": raw_status,
            "display_status": display_status,
            "display_status_zh": display_status_zh,
            "being_tested": being_tested,
            "testing_group": tester_en,
            "collection_id": col["id"],
            "collection_title": col_body["title"],
            "section_order": sm["order"],
            "section_id": sm["id"],
            "section_title": sm["title"],
            "section_title_zh": sm["title_zh"],
            "version": page["version"],
            "first_released_at": c.get("first_released_at", ""),
            "released_at": page.get("released_at", ""),
            "title_markdown": body["title"],
            "title": strip_md_italics(body["title"]),
            "title_zh": strip_md_italics(info["title_zh"]),
            "title_zh_markdown": info["title_zh"],
            "card_short": body["card"]["short"],
            "card_short_zh": strip_md_italics(info["card_short_zh"]),
            "card_text_markdown": body["card"]["text"],
            "card_text": strip_md_italics(body["card"]["text"]),
            "card_text_zh": strip_md_italics(info["card_text_zh"]),
            "significance_markdown": sig_md,
            "summary_markdown": sum_md,
            "outcome_markdown": outcome_md,
            "outcome_zh_markdown": outcome_zh_md,
            "organisms": organisms,
            "research_topics": research_topics,
            "data_modalities": modalities,
            "tools_used": tools_used,
            "keywords": keywords,
            "all_topics": raw_topics,
            "related_ids": [int(r) for r in related_ids],
            "num_blocks": len(blocks),
            "num_evidence_blocks": ev_count,
            "num_validation_blocks": val_count,
            "num_figures": n_figs_non_share,
            "num_files_total": len(file_records),
            "num_references": conj_ref_count,
            "num_data_sources": non_ack_data_count,
            "num_data_accessions": conj_acc_count,
            "has_disclosure": bool(disclosure_md),
            "uses_mgdb": "mgdb" in tools_used,
            "uses_via_align": "via-align" in tools_used,
            "official_url": info["official_url"],
            "local_readme": f"{info['rel_dir']}/README.md",
            "local_readme_zh": f"{info['rel_dir']}/README.zh.md",
            "local_json": f"{info['rel_dir']}/page.json",
            "hero_figure": f"{info['rel_dir']}/figure.svg",
            "share_image": f"{info['rel_dir']}/share.png",
            "content_sha256": page.get("content_sha256", ""),
        })

        # Shared helpers for English & Chinese conjecture pages
        year = (page.get("released_at") or "2026")[:4]
        plain_title = strip_md_italics(body["title"])
        ver_num = page["version"]
        bib = (
            f"@misc{{cc_{cid}_{year},\n"
            f"  author = {{Claude}},\n"
            f"  title = {{{{{bibtex_escape(body['title'])}}}}},\n"
            f"  howpublished = {{Claude Conjectures, Anthropic}},\n"
            f"  year = {{{year}}},\n"
            f"  note = {{Version {ver_num}}},\n"
            f"  url = {{{info['official_url']}}}\n"
            f"}}"
        )
        sorted_assets = sorted(
            file_records,
            key=lambda x: (0 if x["file_name"] == "figure.svg" else (2 if x["file_name"] == "share.png" else 1), x["file_name"]),
        )
        refs_formatted = format_references_md(conj_refs)

        # =====================================================================
        # A. Write CLEANED ENGLISH README.md
        # =====================================================================
        heading_prefix_en = "Finding" if raw_status == "finding" else "Conjecture"
        en_toc = [
            "[Significance](#significance-if-true)" if raw_status != "refuted" else "[Significance](#significance-if-it-had-been-true)",
            "[Summary](#summary)",
            "[Figure](#overview-figure)",
            "[Evidence](#computational-evidence)",
        ]
        if val_count:
            en_toc.append("[Validation](#experimental-validation)")
        en_toc.extend(["[Follow-ups](#potential-follow-ups)", "[Data Sources](#data-sources--public-accessions)", "[References](#references)"])

        en_lines = [
            f"[← Home](../../../README.md) · [Chapter {sm['roman']}: {sm['title']}](../README.md) · **[中文精译版](./README.zh.md)** / English · [Official Page ↗]({info['official_url']})",
            "",
            f"# {heading_prefix_en} #{cid}: {body['title']}",
            "",
            f"> **{body['card']['short']}** — {body['card']['text']}",
            "",
            f"**Quick Jump:** {' · '.join(en_toc)}",
            "",
            "| Field | Value |",
            "|---|---|",
            f"| **ID / Status** | `#{cid}` (`{info['c_slug']}`) · {display_status} |",
            f"| **Chapter** | Catalog I: *Genome Gazing* — Chapter {sm['roman']}: {sm['title']} |",
            f"| **Version** | `v{ver_num}` (first released `{c.get('first_released_at', '')[:10]}`, updated `{page.get('released_at', '')[:10]}`) |",
            f"| **Organisms** | {', '.join(organisms) if organisms else '—'} |",
            f"| **Topics** | {', '.join(research_topics) if research_topics else '—'} |",
            f"| **Data Modalities** | {', '.join(modalities) if modalities else '—'} |",
            f"| **Tools** | {', '.join(tools_used) if tools_used else '—'} |",
            f"| **Contents** | {plural(ev_count, 'evidence block')} · {plural(n_figs_non_share, 'figure')} · {plural(non_ack_data_count, 'data source')} ({plural(conj_acc_count, 'accession')}) · {plural(conj_ref_count, 'reference')} |",
            f"| **Files** | [`README.zh.md`](./README.zh.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |",
            "",
        ]
        if keywords:
            en_lines.extend([f"<sub>**Keywords:** {' · '.join(keywords)}</sub>", ""])

        ev_idx = 0
        ev_header_done = False
        val_header_done = False
        dat_header_done = False

        for b in blocks:
            lbl = b.get("label", "")
            hd = (b.get("heading") or "").strip()
            bmd = (b.get("markdown") or "").strip()
            if lbl == "outcome":
                en_lines.extend(["## Outcome / Status", "", linkify_citations(bmd), ""])
            elif lbl == "significance":
                sig_title = "Significance if it had been true" if raw_status == "refuted" else "Significance if true"
                en_lines.extend([f"## {sig_title}", "", linkify_citations(bmd), ""])
            elif lbl == "summary":
                en_lines.extend(["## Summary", "", linkify_citations(bmd), ""])
            elif lbl == "figure":
                en_lines.extend(["## Overview Figure", "", linkify_citations(bmd), ""])
            elif lbl == "evidence":
                if not ev_header_done:
                    en_lines.extend(["## Computational Evidence", ""])
                    ev_header_done = True
                ev_idx += 1
                en_lines.extend([f"### Evidence {ev_idx}: {hd}" if hd else f"### Evidence {ev_idx}", "", format_cleaned_evidence_block(bmd, "en"), ""])
            elif lbl == "validation":
                if not val_header_done:
                    en_lines.extend(["## Experimental Validation", ""])
                    val_header_done = True
                en_lines.extend([f"### {hd}" if hd else "### Experimental evidence", "", format_cleaned_evidence_block(bmd, "en"), ""])
            elif lbl == "questions":
                en_lines.extend(["## Potential Follow-ups", "", linkify_citations(bmd), ""])
            elif lbl == "references":
                en_lines.extend(["## References", "", refs_formatted, ""])
            elif lbl == "data":
                if not dat_header_done:
                    en_lines.extend(["## Data Sources & Public Accessions", ""])
                    dat_header_done = True
                intro, tail = split_data_block(bmd)
                en_lines.extend([f"### {hd or 'Data Source'}", "", format_cleaned_data_block(intro, tail, "en"), ""])
            elif lbl == "disclosure":
                en_lines.extend([f"## {hd or 'Disclosure'}", "", f"> {bmd}", ""])
            else:
                en_lines.extend([f"## {hd or lbl.title()}", "", linkify_citations(bmd), ""])

        if related_ids:
            en_lines.extend(["## Related Conjectures", ""])
            for rid in related_ids:
                rinfo = entry_lookup.get(rid)
                if rinfo:
                    en_lines.append(
                        f"- [#{rinfo['cid']} — {rinfo['entry']['title']}](../../{rinfo['sec']['slug']}/{rinfo['c_slug']}/README.md) "
                        f"([中文版](../../{rinfo['sec']['slug']}/{rinfo['c_slug']}/README.zh.md)) *(Chapter {rinfo['sec']['roman']}: {rinfo['sec']['title']})*"
                    )
            en_lines.append("")

        en_lines.extend([
            "## Local Assets (SHA-256 Verified)",
            "",
            "<details>",
            f"<summary><strong>View all {len(sorted_assets)} verified figure/asset files</strong></summary>",
            "",
            "| File | Kind | Size | SHA-256 |",
            "|---|---|---:|---|",
        ])
        for fr in sorted_assets:
            en_lines.append(f"| [`{fr['file_name']}`](./{fr['file_name']}) | `{fr['file_kind']}` | {format_bytes(fr['bytes'])} | `{fr['sha256'][:16]}…` |")
        en_lines.extend([
            "",
            "</details>",
            "",
            "## Citation",
            "",
            f"Claude ({year}). *{plain_title}* (Version {ver_num}). Claude Conjectures, Anthropic. {info['official_url']}",
            "",
            "```bibtex",
            bib,
            "```",
            "",
        ])
        (c_dir / "README.md").write_text("\n".join(en_lines), encoding="utf-8")

        # =====================================================================
        # B. Write CLEANED STANDALONE CHINESE README.zh.md
        # =====================================================================
        if tz:
            zh_built_count += 1
            heading_prefix_zh = "已验证发现" if raw_status == "finding" else "猜想"
            zh_toc = [
                "[成立意义](#成立意义)",
                "[摘要](#摘要)",
                "[概览主图](#概览主图)",
                "[计算证据](#计算证据)",
            ]
            if val_count:
                zh_toc.append("[实验验证](#实验验证)")
            zh_toc.extend(["[后续研究方向](#潜在后续研究方向)", "[公开数据源](#公开数据来源与-accession)", "[参考文献](#参考文献)"])

            orgs_zh = [f"{ORGANISM_ZH[o]} ({o})" for o in organisms]
            tops_zh = [f"{TOPIC_ZH[t]}" for t in research_topics]
            mods_zh = [f"{MODALITY_ZH[m]}" for m in modalities]

            zh_lines = [
                f"[← 仓库首页](../../../README.md) · [270 篇中文总目录](../../../CATALOG.zh.md) · [第 {sm['roman']} 章：{sm['title_zh']}](../README.md) · **中文版** / [English Original](./README.md) · [官方原页 ↗]({info['official_url']})",
                "",
                f"# {heading_prefix_zh} #{cid}：{info['title_zh']}",
                "",
                f"<sub>英文原题：{body['title']}</sub>",
                "",
                f"> **{info['card_short_zh']}** — {info['card_text_zh']}",
                "",
                f"**快速导航**：{' · '.join(zh_toc)}",
                "",
                "| 项目 | 内容 |",
                "|---|---|",
                f"| **编号与状态** | `#{cid}`（`{info['c_slug']}`） · {display_status_zh} |",
                f"| **所属目录与章节** | 目录 I：《基因组凝视（*Genome Gazing*）》— 第 {sm['roman']} 章：{sm['title_zh']}（{sm['title']}） |",
                f"| **版本与发布时间** | `v{ver_num}`（首次发布 `{c.get('first_released_at', '')[:10]}`, 页面更新 `{page.get('released_at', '')[:10]}`） |",
                f"| **涉及生物类群** | {', '.join(orgs_zh) if orgs_zh else '—'} |",
                f"| **研究主题** | {', '.join(tops_zh) if tops_zh else '—'} |",
                f"| **数据模态** | {', '.join(mods_zh) if mods_zh else '—'} |",
                f"| **使用工具** | {', '.join(tools_used) if tools_used else '—'} |",
                f"| **内容规模** | {ev_count} 组计算证据 · {n_figs_non_share} 张正文配图 · {non_ack_data_count} 个数据来源（{conj_acc_count} 条 Accession） · {conj_ref_count} 篇参考文献 |",
                f"| **本地文件** | [英文原版 `README.md`](./README.md) · [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |",
                "",
            ]
            if keywords:
                zh_lines.extend([f"<sub>**英文原站关键词**：{' · '.join(keywords)}</sub>", ""])

            ev_idx = 0
            ev_header_done = False
            val_header_done = False
            dat_header_done = False

            for b in blocks:
                bid = b.get("id", "")
                lbl = b.get("label", "")
                en_hd = (b.get("heading") or "").strip()
                en_md = (b.get("markdown") or "").strip()
                zb = tz_block_map.get(bid, {})
                zh_hd = clean_cjk_italics((zb.get("heading_zh") or "").strip())
                zh_md = clean_cjk_italics((zb.get("markdown_zh") or "").strip())

                if lbl == "outcome":
                    zh_lines.extend(["## 验证进展与结果", "", linkify_citations(zh_md or en_md), ""])
                elif lbl == "significance":
                    zh_lines.extend(["## 成立意义", "", linkify_citations(zh_md or en_md), ""])
                elif lbl == "summary":
                    zh_lines.extend(["## 摘要", "", linkify_citations(zh_md or en_md), ""])
                elif lbl == "figure":
                    zh_lines.extend(["## 概览主图", "", linkify_citations(zh_md or en_md), ""])
                elif lbl == "evidence":
                    if not ev_header_done:
                        zh_lines.extend(["## 计算证据", ""])
                        ev_header_done = True
                    ev_idx += 1
                    zh_lines.extend([f"### 证据 {ev_idx}：{zh_hd or en_hd}", "", format_cleaned_evidence_block(zh_md or en_md, "zh"), ""])
                elif lbl == "validation":
                    if not val_header_done:
                        zh_lines.extend(["## 实验验证", ""])
                        val_header_done = True
                    zh_lines.extend([f"### {zh_hd or en_hd or '实验证据'}", "", format_cleaned_evidence_block(zh_md or en_md, "zh"), ""])
                elif lbl == "questions":
                    zh_lines.extend(["## 潜在后续研究方向", "", linkify_citations(zh_md or en_md), ""])
                elif lbl == "references":
                    zh_lines.extend([
                        "## 参考文献",
                        "",
                        "<sub>注：参考文献保留官方标准英文书目格式与原始 DOI 链接，正文上标编号可直接点击跳转至对应条目。</sub>",
                        "",
                        refs_formatted,
                        "",
                    ])
                elif lbl == "data":
                    if not dat_header_done:
                        zh_lines.extend(["## 公开数据来源与 Accession", ""])
                        dat_header_done = True
                    _, raw_tail = split_data_block(en_md)
                    zh_lines.extend([
                        f"### {zh_hd or en_hd or '数据来源'}",
                        "",
                        format_cleaned_data_block(zh_md, raw_tail, "zh"),
                        "",
                    ])
                elif lbl == "disclosure":
                    zh_lines.extend([f"## {zh_hd or '利益与专利披露'}", "", f"> {zh_md or en_md}", ""])
                else:
                    zh_lines.extend([f"## {zh_hd or en_hd or lbl}", "", linkify_citations(zh_md or en_md), ""])

            if related_ids:
                zh_lines.extend(["## 相关猜想推荐", ""])
                for rid in related_ids:
                    rinfo = entry_lookup.get(rid)
                    if rinfo:
                        zh_lines.append(
                            f"- **[#{rinfo['cid']} — {rinfo['title_zh']}](../../{rinfo['sec']['slug']}/{rinfo['c_slug']}/README.zh.md)** "
                            f"([English](../../{rinfo['sec']['slug']}/{rinfo['c_slug']}/README.md)) · *第 {rinfo['sec']['roman']} 章：{rinfo['sec']['title_zh']}*"
                        )
                zh_lines.append("")

            zh_lines.extend([
                "## 本地文件（SHA-256 已校验）",
                "",
                "<details>",
                f"<summary><strong>展开查看本猜想全部 {len(sorted_assets)} 个已校验配图与文件</strong></summary>",
                "",
                "| 文件 | 类型 | 大小 | SHA-256 |",
                "|---|---|---:|---|",
            ])
            kind_zh_map = {"hero_figure": "概览主图", "evidence_figure": "证据/实验配图", "share_card": "分享预览卡"}
            for fr in sorted_assets:
                zh_lines.append(
                    f"| [`{fr['file_name']}`](./{fr['file_name']}) | {kind_zh_map.get(fr['file_kind'], fr['file_kind'])} | {format_bytes(fr['bytes'])} | `{fr['sha256'][:16]}…` |"
                )
            zh_lines.extend([
                "",
                "</details>",
                "",
                "## 学术引用格式",
                "",
                f"Claude ({year}). *{plain_title}* (Version {ver_num}). Claude Conjectures, Anthropic. {info['official_url']}",
                "",
                "```bibtex",
                bib,
                "```",
                "",
            ])
            (c_dir / "README.zh.md").write_text("\n".join(zh_lines), encoding="utf-8")

    # =========================================================================
    # C. Build Rich Chinese-First Chapter READMEs (8 chapters)
    # =========================================================================
    row_by_id = {r["id"]: r for r in conjecture_rows}
    for s in sections:
        sm = sec_meta[s["id"]]
        s_infos = section_entries[s["id"]]
        s_rows = [row_by_id[i["cid"]] for i in s_infos]
        n_findings = sum(1 for r in s_rows if r["status"] == "finding")
        n_testing = sum(1 for r in s_rows if r["being_tested"] and r["status"] != "finding")
        n_figs = sum(r["num_figures"] for r in s_rows)
        n_acc = sum(r["num_data_accessions"] for r in s_rows)
        top_orgs = Counter(o for r in s_rows for o in r["organisms"]).most_common(6)
        top_tops = Counter(t for r in s_rows for t in r["research_topics"]).most_common(6)

        ch_lines = [
            f"[← 返回仓库首页](../../README.md) · [全量 270 篇中文总目录](../../CATALOG.zh.md) · [官方章节页 ↗]({BASE_URL}/{col_body['address']}/{sm['id']})",
            "",
            f"# 第 {sm['roman']} 章：{sm['title_zh']}",
            "",
            f"<sub>Chapter {sm['roman']}: {sm['title']}</sub>",
            "",
            f"![第 {sm['roman']} 章：{sm['title_zh']}](../../{sm['artwork']})",
            "",
            "## 本章科学主题导读",
            "",
            sm["intro_zh"],
            "",
            f"- **本章猜想数量**：**{len(s_rows)} 篇**（含 **{n_findings}** 篇已实验验证 Finding、**{n_testing}** 篇正在实验验证中）",
            f"- **归档高清配图**：**{n_figs} 张** SVG/PNG 正文图（另含 {len(s_rows)} 张预览卡片）",
            f"- **关联公共数据 Accession**：**{n_acc:,} 条**",
            f"- **主要涉及物种**：" + (" · ".join(f"{ORGANISM_ZH[k]} (`{v}`)" for k, v in top_orgs) if top_orgs else "—"),
            f"- **核心研究主题**：" + (" · ".join(f"{TOPIC_ZH[k]} (`{v}`)" for k, v in top_tops) if top_tops else "—"),
            "",
            "## 本章全部猜想目录（点击标题直达中文精译版）",
            "",
            "| 序号 | 编号 | 状态 | 中文标题与核心摘要 | 语言版本 | 配图 | 数据源 (Accession) | 原站 |",
            "|---:|---|---|---|---|---:|---:|---|",
        ]
        for local_idx, r in enumerate(s_rows, 1):
            badge = "**已验证 Finding**" if r["status"] == "finding" else ("*实验验证中*" if r["being_tested"] else "开放猜想")
            title_cell = f"**[{r['title_zh_markdown']}](./{r['slug']}/README.zh.md)**<br/><sub>{r['card_short_zh']} · {r['title']}</sub>"
            lang_cell = f"[中文](./{r['slug']}/README.zh.md) / [EN](./{r['slug']}/README.md)"
            ch_lines.append(
                f"| {local_idx} | `#{r['id']}` | {badge} | {title_cell} | {lang_cell} | {r['num_figures']} | {r['num_data_sources']} ({r['num_data_accessions']}) | [↗]({r['official_url']}) |"
            )
        ch_lines.append("")
        (CONJ_ROOT / sm["slug"] / "README.md").write_text("\n".join(ch_lines), encoding="utf-8")

    # =========================================================================
    # D. Build Master All-in-One Chinese Catalog (CATALOG.zh.md)
    # =========================================================================
    cat_lines = [
        "[← 返回仓库首页](./README.md) · [数据集说明](./datasets/README.md) · [官方文档中文版](./docs/README.md) · [官方门户 ↗](https://conjectures.claude.com/genome-gazing)",
        "",
        "# Claude Conjectures 全量 270 篇中文总目录（Catalog I：*Genome Gazing*）",
        "",
        "> 本页按官方 8 大章节顺序汇总全部 **270 篇生物学猜想**的中文标题、一句话导读、验证状态、配图与公开数据规模。可使用浏览器 `Ctrl+F` 在单页内快速检索全部 270 篇猜想，点击标题即刻进入独立中文精译页面（`README.zh.md`）。",
        "",
        "## 章节快速跳转",
        "",
    ]
    for s in sections:
        sm = sec_meta[s["id"]]
        cnt = len(section_entries[s["id"]])
        cat_lines.append(f"- [第 {sm['roman']} 章：{sm['title_zh']}（{cnt} 篇）](#chapter-{sm['order']})")
    cat_lines.append("")

    for s in sections:
        sm = sec_meta[s["id"]]
        s_rows = [row_by_id[i["cid"]] for i in section_entries[s["id"]]]
        cat_lines.extend([
            f'---',
            "",
            f'<a id="chapter-{sm["order"]}"></a>',
            f"## 第 {sm['roman']} 章：{sm['title_zh']}（{len(s_rows)} 篇）",
            "",
            f"<sub>{sm['title']} · [进入本章详细导读页](./conjectures/{sm['slug']}/README.md)</sub>",
            "",
            "| # | 编号 | 状态 | 中文标题与核心看点 | 入口 | 配图 / 数据 |",
            "|---:|---|---|---|---|---|",
        ])
        for i_row, r in enumerate(s_rows, 1):
            badge = "**Finding**" if r["status"] == "finding" else ("*在研*" if r["being_tested"] else "猜想")
            cat_lines.append(
                f"| {i_row} | `#{r['id']}` | {badge} | **[{r['title_zh_markdown']}](./{r['local_readme_zh']})**<br/><sub>{r['card_short_zh']}</sub> | [中文](./{r['local_readme_zh']}) · [EN](./{r['local_readme']}) | {r['num_figures']} 图 / {r['num_data_accessions']} 条 |"
            )
        cat_lines.append("")
    (REPO_DIR / "CATALOG.zh.md").write_text("\n".join(cat_lines), encoding="utf-8")

    # =========================================================================
    # E. Export All Structured Datasets (CSV, JSONL, Parquet)
    # =========================================================================
    def export_table(name: str, rows: list[dict], csv_cols: list[str] | None = None, write_json_array: bool = False):
        if not rows:
            return
        cols = csv_cols or list(rows[0].keys())
        write_csv(DATASETS_DIR / f"{name}.csv", rows, cols)
        write_jsonl(DATASETS_DIR / f"{name}.jsonl", rows)
        if write_json_array:
            (DATASETS_DIR / f"{name}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        pd.DataFrame(rows).to_parquet(DATASETS_DIR / f"{name}.parquet", index=False)

    conj_csv_cols = [
        "catalog_rank", "id", "slug", "status", "display_status", "display_status_zh",
        "being_tested", "testing_group", "collection_id", "collection_title",
        "section_order", "section_id", "section_title", "section_title_zh",
        "version", "first_released_at", "released_at",
        "title_zh", "title", "card_short_zh", "card_short", "card_text_zh", "card_text",
        "organisms", "research_topics", "data_modalities", "tools_used", "keywords",
        "related_ids", "num_blocks", "num_evidence_blocks", "num_validation_blocks",
        "num_figures", "num_files_total", "num_references", "num_data_sources",
        "num_data_accessions", "has_disclosure", "uses_mgdb", "uses_via_align",
        "official_url", "local_readme_zh", "local_readme", "local_json",
        "hero_figure", "share_image", "content_sha256",
    ]
    export_table("conjectures", conjecture_rows, conj_csv_cols, write_json_array=True)
    export_table("blocks", block_rows)
    export_table("data_sources", data_source_rows)
    export_table("data_accessions", accession_rows)
    export_table("references", reference_rows)
    export_table("figures_manifest", figure_rows, write_json_array=True)
    export_table("topics_index", topic_rows)
    export_table("related_graph", related_rows)

    # =========================================================================
    # F. Rich Chinese-First datasets/README.md
    # =========================================================================
    total_fig_bytes = sum(fr["bytes"] for fr in figure_rows)
    db_cat_counts = Counter(r["database_category"] for r in accession_rows)
    org_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "organism")
    top_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "topic")
    mod_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "modality")
    findings_list = [r for r in conjecture_rows if r["status"] == "finding"]
    being_tested_list = [r for r in conjecture_rows if r["being_tested"] and r["status"] != "finding"]

    ds_readme = [
        "[← 返回仓库首页](../README.md) · [270 篇中文总目录](../CATALOG.zh.md) · [官方文档中文版](../docs/README.md)",
        "",
        "# Claude Conjectures 结构化数据集说明（`datasets/`）",
        "",
        "本目录包含由官方原始 JSON 快照（`raw/index.json` 与全部 270 份 `conjectures/<章节>/c<编号>/page.json`）及完整中文精译语料确定性构建的**全套分析就绪数据集**。",
        "",
        "每张核心数据表均同步提供三种标准格式，满足不同科研与工程场景：",
        "- **`.csv`**：通用表格格式，可直接用 Excel、R、Python `csv`/`pandas` 打开；",
        "- **`.jsonl`**：按行存储的 JSON Lines，适合大模型微调、RAG 检索与流式处理；",
        "- **`.parquet`**：列式压缩格式（保留原生数组列类型），适合 `pandas`、`polars`、`DuckDB` 与 Hugging Face `datasets` 高速分析。",
        "",
        "---",
        "",
        "## 一、数据表清单与核心字段说明",
        "",
        "| 数据表 | 行数 | 提供格式 | 用途与关键字段说明 |",
        "|---|---:|---|---|",
        f"| `conjectures` | {len(conjecture_rows):,} | `.csv`, `.jsonl`, `.json`, `.parquet` | **270 篇猜想总表**：中英文标题（`title_zh` / `title`）、中英文卡片摘要（`card_short_zh` / `card_text_zh`）、章节（`section_id` / `section_title_zh`）、验证状态与测试机构（`status` / `being_tested` / `testing_group`）、官方分类标签数组（`organisms` / `research_topics` / `data_modalities` / `tools_used`）、配图与 Accession 统计、本地中英文路径与 `content_sha256` |",
        f"| `translations_zh` | {zh_built_count:,} | `.jsonl` | **全量中文精译结构化语料**：每篇猜想的完整中文标题、卡片摘要及逐块 `blocks[*].heading_zh` / `markdown_zh` 原文（含全部证据、局限性与技术细节） |",
        f"| `blocks` | {len(block_rows):,} | `.csv`, `.jsonl`, `.parquet` | **全量内容块表**：拆解全部 270 篇猜想的 4,169 个原始区块（`significance` / `summary` / `figure` / `evidence` / `validation` / `outcome` / `questions` / `references` / `data` / `disclosure`），附字符数、内联图文件名与外链计数 |",
        f"| `data_sources` | {len(data_source_rows):,} | `.csv`, `.jsonl`, `.parquet` | **数据来源区块表**：全部 1,711 个数据区块及 JGI 致谢区块，含数据描述、`accession_count`、`accessions` 与 `urls` 数组 |",
        f"| `data_accessions` | {len(accession_rows):,} | `.csv`, `.jsonl`, `.parquet` | **公共生物数据库 Accession 明细表**：提取全部 **{len(accession_rows):,}** 条公开数据库编号（同时覆盖超链接与 Markdown 表格内裸编号），附标准化数据库分类（`database_category`）、域名与直达 URL，便于直接批量下载测序/质谱/结构原始数据 |",
        f"| `references` | {len(reference_rows):,} | `.csv`, `.jsonl`, `.parquet` | **参考文献表**：解析自全部 270 篇猜想的 {len(reference_rows):,} 条编号文献引用，自动抽取 `doi` 与文献直达 `url` |",
        f"| `figures_manifest` | {len(figure_rows):,} | `.csv`, `.jsonl`, `.json`, `.parquet` | **配图资产校验清单**：全部 1,312 张 SVG/PNG 配图（{total_fig_bytes/(1024*1024):.2f} MB）的本地路径、官方源 URL、精确字节数、SHA-256 哈希与校验标记（`sha256_verified = True`） |",
        f"| `topics_index` | {len(topic_rows):,} | `.csv`, `.jsonl`, `.parquet` | **多维标签长表**：按 Anthropic 官方词表将全部标签划分为 `organism`（物种）、`topic`（主题）、`modality`（数据模态）、`tool`（工具）与 `keyword`（自由关键词）五类，方便做交叉聚合统计 |",
        f"| `related_graph` | {len(related_rows):,} | `.csv`, `.jsonl`, `.parquet` | **猜想关联知识图谱**：记录官方推荐的 1,080 条有向关联边 `(source_id, target_id)`（平均每篇猜想关联 4 篇相关猜想） |",
        "",
        "---",
        "",
        "## 二、10,962 条公共生物数据库 Accession 分布",
        "",
        "| 数据库类别（英文键） | 中文说明 | Accession 条目数 |",
        "|---|---|---:|",
    ]
    for cat, cnt in db_cat_counts.most_common():
        ds_readme.append(f"| `{cat}` | {DB_CAT_ZH.get(cat, cat)} | {cnt:,} |")

    ds_readme.extend([
        "",
        "---",
        "",
        "## 三、科研与生信快速上手代码（Python / DuckDB）",
        "",
        "```python",
        "import pandas as pd",
        "",
        "# 1. 加载 270 篇中英双语猜想主表与 10,962 条公开数据库 Accession",
        "conjs = pd.read_parquet('datasets/conjectures.parquet')",
        "accs  = pd.read_parquet('datasets/data_accessions.parquet')",
        "refs  = pd.read_parquet('datasets/references.parquet')",
        "",
        "# 2. 查看 4 篇已获湿实验验证的 Finding（中文标题 + 英文原题）",
        "print(conjs[conjs['status'] == 'finding'][['id', 'section_title_zh', 'title_zh']])",
        "",
        "# 3. 筛选所有涉及“人类 (Humans)”或“质谱数据 (Mass spectra)”的猜想",
        "human_conjs = conjs[conjs['organisms'].apply(lambda xs: 'Humans' in xs)]",
        "print(human_conjs[['id', 'title_zh', 'local_readme_zh']])",
        "",
        "# 4. 批量导出基因编辑章节涉及的全部 RCSB PDB 三维结构编号",
        "ge_pdb = accs[(accs['section_id'] == 'gene-editors') & (accs['database_category'] == 'RCSB PDB')]",
        "print(ge_pdb[['conjecture_id', 'accession', 'url']].drop_duplicates().head(15))",
        "",
        "# 5. 用 DuckDB 一行 SQL 跨表统计每个章节关联的 NCBI BioProject 数量",
        "import duckdb",
        "print(duckdb.sql('''",
        "    SELECT c.section_title_zh, COUNT(DISTINCT a.accession) AS bioprojects",
        "    FROM 'datasets/data_accessions.parquet' a",
        "    JOIN 'datasets/conjectures.parquet' c ON a.conjecture_id = c.id",
        "    WHERE a.database_category = 'NCBI BioProject'",
        "    GROUP BY 1 ORDER BY 2 DESC",
        "''').df())",
        "```",
        "",
    ])
    (DATASETS_DIR / "README.md").write_text("\n".join(ds_readme), encoding="utf-8")

    # =========================================================================
    # G. Rich, Publication-Grade Chinese-First Root README.md
    # =========================================================================
    max_org_cnt = org_counts.most_common(1)[0][1]
    max_top_cnt = top_counts.most_common(1)[0][1]

    tester_zh_map = {
        "Anthropic": "Anthropic 内部实验室",
        "Johns Hopkins University": "约翰斯·霍普金斯大学（Johns Hopkins University）",
        "the Institute of Evolutionary Biology (IBE), Spain": "西班牙进化生物学研究所（IBE, Spain）",
        "Indiana University Bloomington": "印第安纳大学伯明顿分校（Indiana University Bloomington）",
        "the University of Chicago": "芝加哥大学（University of Chicago）",
        "": "社区/合作实验室测试中",
    }

    paper_six = [
        (4, "土壤细菌疑似将有义密码子 GAA 编码为第 23 种氨基酸（高半胱氨酸磺酸）", "若证实，将是 2002 年吡咯赖氨酸之后首个全新遗传编码氨基酸，且首次出现在有义密码子而非终止密码子，获 4 地土壤质谱与 681 个基因组双重支持。"),
        (24, "海洋动基体线粒体 mRNA 没有独立基因，而是由数百条小向导 RNA 3′→5′ 拼接而成", "必需基因 *cox1* 在基因组中找不到完整编码区，却能由数千个 ~800 bp 微环 DNA 转录出的 ~35 nt 重叠向导 RNA 拼出超 500 个密码子，并捕获到正在组装中的中间体转录本。"),
        (1, "有柄纤毛虫约 700 个基因由密集交替的 1-nt / 2-nt 微外显子拼接成完整密码子", "传统剪接的外显子通常跨越多个密码子，而 3 种缘毛目纤毛虫的数百个基因被极短内含子切碎为 1–2 个碱基长的外显子阵列，RNA-seq 证实其被精准剪接还原。"),
        (22, "鲨鱼与鳐鱼的“隐形”主力嗅觉受体：被长期忽视的 GPR139 样受体大家族", "软骨鱼类基因组中存在数百至数千个未充分注释的 GPR139-like 基因，在 3 种鲨鱼 5 份嗅囊转录组中的表达量是已知 4 大脊椎动物嗅觉受体家族总和的 24–42 倍。"),
        (37, "昆虫共生菌 *Wolbachia* 编码天然可编程碱基编辑器，可定向改写宿主 rRNA 基因", "跨 448 个鳞翅目基因组的 k-mer GWAS 将宿主 rRNA 位点特异性、可遗传的 C→T 突变直接锁定至共生菌 *Wolbachia* 的 TALE 样串联重复蛋白。"),
        (39, "毛霉目真菌中的“病毒样环状 DNA 群（Ring Swarms）”：介于病毒与质粒之间的新实体", "235/1,101 株毛霉目真菌携带数百个长度相近的单基因小型环状 DNA，整体保留 15/19 个巨病毒复制与转录核心基因但完全缺乏衣壳蛋白，且可稳定垂直遗传至少 10 代。"),
    ]

    root_lines = [
        "# Claude Conjectures — 全量中文精译、高清配图与结构化数据集归档",
        "",
        "![Claude Conjectures: Catalog I — Genome Gazing](./site/assets/og-site.jpg)",
        "",
        "> **Anthropic [Claude Conjectures](https://conjectures.claude.com)（目录 I：《基因组凝视 / *Genome Gazing*》，2026 年 12 月 17 日发布）完整、SHA-256 全量校验的开源中文精译与科研数据集归档仓库。**",
        ">",
        f"> 本仓库不仅完整镜像了官网全部 **{len(conjecture_rows)} 篇生物学猜想**的原始 JSON、**{len(figure_rows):,} 张高清 SVG/PNG 配图（63.03 MB）**、**19 张站点编辑插画**、**53 页官方技术论文 PDF** 与**全部站内方法/工具/资助文档**，更完成了两项深度二次加工：",
        f"> 1. **全部 270 篇独立完整中文精译版（`README.zh.md`）+ 站内文档与论文中文导读**——逐段忠实翻译每一项计算证据、实验验证、局限性与技术细节，同时 100% 原样保留全部 **{len(accession_rows):,} 条公共生物数据库 Accession 链接**、图注配图与官方 BibTeX 引用；",
        "> 2. **面向 GitHub 深度阅读的全面排版清洗 + 三格式数据集（`CSV` / `JSONL` / `Parquet`）**——正文文献引用 `[1][2]` 全部清洗为可点击跳转上标、局限性独立高亮、`Data/Inputs/Method/Outputs` 与长达百行的 Accession 列表按需折叠收纳，开箱即读、开箱即算。",
        "",
        "**快速入口**："
        "[📑 全量 270 篇中文总目录 (`CATALOG.zh.md`)](./CATALOG.zh.md) · "
        "[🧪 4 项已验证发现](#sec-findings) · "
        "[🌟 论文精讲 6 大颠覆性猜想](#sec-paper6) · "
        "[📚 八大章节导航](#sec-chapters) · "
        "[📊 结构化数据集 (`datasets/`)](./datasets/README.md) · "
        "[📄 53 页论文中文精读](./docs/paper-summary.zh.md) · "
        "[🧰 站内中文文档 (`docs/`)](./docs/README.md)",
        "",
        "---",
        "",
        "## 一、什么是 Claude Conjectures？",
        "",
        "**Claude Conjectures** 是 Anthropic 分子生物学团队于 **2026 年 12 月 17 日**推出的开放科学计划。团队部署了成千上万个自主协作的 Claude 智能体，在公开的基因组、宏基因组、转录组、蛋白质组与预测蛋白质结构数据库中大规模搜寻人类尚未注意到的异常生物学规律，筛选出数百个证据扎实、极具科学潜力的候选发现向全球学界免费公开。",
        "",
        "### 为什么称为“猜想（Conjecture）”而不是“发现（Finding）”？",
        "",
        "在官网设定中，每一条科学主张都遵循严格的**三阶段生命周期**（详见 [关于项目中文版](./docs/about.zh.md)）：",
        "",
        "1. **线索（Lead）**：Claude 智能体大规模扫描公共生物学数据，自主编写分析脚本或直接阅读 DNA/蛋白序列，记录异常规律；其他智能体负责复现分析、检验反证并打分。",
        "2. **猜想（Conjecture）**：Anthropic 人类科学家逐一审查高分线索，并与 Claude 协作进一步加固或证伪。当至少有一位科学家认为其证据充分、值得投入湿实验检验时，即作为“猜想”公开发布。它们尚未经过同行评审或全部实验证实——部分最终可能被证伪，但一旦获证实往往具有重大生物学意义。",
        "3. **发现（Finding）**：仅当**直接湿实验证据**证实该机制时，猜想才升级为“发现”。首批 270 篇中已有 **4 篇**获 Anthropic 湿实验证实，另有 **18 篇**正在 Anthropic 及合作高校（约翰斯·霍普金斯大学、芝加哥大学、印第安纳大学、西班牙 IBE 等）实验室测试中。",
        "",
        r"> **1 亿美元实验室验证资助计划**：为推动社区验证其余 248 篇开放猜想，Anthropic 同步设立最高 **\$100,000,000（1 亿美元）**探索资助基金——每个获选高校/非营利实验室项目可获 **\$120,000 现金**（含最高 \$20,000 间接费）+ **\$100,000 Claude 算力额度**，实验所得数据与知识产权 **100% 归研究者及其机构所有**（仅要求 6 个月内公开结果，含阴性结果）。详见 [资助 FAQ 中文版](./docs/grants-faq.zh.md) 与 [官方项目条款](./docs/grant-terms.md)。",
        "",
        "---",
        "",
        "## 二、Anthropic 如何用 AI Agent 发现这 270 个猜想？（53 页论文核心速览）",
        "",
        "据配套 53 页技术报告 *Scaling agentic discovery reveals anomalous biological phenomena*（[本地 PDF 原文](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) · [中文深度精读](./docs/paper-summary.zh.md)），这批猜想源自**三大不同数据层次的 AI 智能体科研战役**：",
        "",
        "| 科研战役 | 输入数据规模 | 智能体工作模式 | 代表性产出 |",
        "|---|---|---|---|",
        "| **1. 原始基因组直读（Genome Gazing）** | ~53 万个基因组与重叠群，约 **6,000 亿碱基**（最高 64 kb 窗口） | 直接让 Claude 阅读原始 DNA 序列并自由编写生信工具、查询 `mgdb` 交叉验证 | 大肠杆菌 *ebg* 50 年悬案（#32）、第 23 种氨基酸候选（#4）、1–2 nt 微外显子（#1） |",
        "| **2. 既有生信成果再挖掘（FLSHclust 等）** | 人类已发表的大规模蛋白聚类（80 亿原核蛋白聚类结果） | 对重复序列旁侧的未知蛋白做 AlphaFold2 建模、结构检索与宿主位点贫乏检验 | 全新噬菌体 RNA 引导 8-bp 核酸酶家族 **FRIDGE（#31）** |",
        "| **3. Agent 自建结构引擎比对（VIA-align）** | **227 万个**蛋白三维结构（绝大多数为预测结构） | Agent 自主开发比 DALI 快约 **380 倍**的开源比对工具 `VIA-align`，完成 **2.6 万亿次**全对全比对（产出 73,000 条线索） | 石珊瑚 Eco29kI 限制酶（#33）、动物 Polinton 转座子自剪接内含肽（#34） |",
        "",
        "### 核心量化亮点（Scaling Laws）",
        "",
        "- **四级筛选漏斗**：**~230 万条唯一线索** → **33.1 万条**跨智能体复核延展 → **~6 万条**提交内部人类评审论坛 → 科学家人工深度介入 **~2,000 条** → 最终精选发布 **270 篇公开猜想**。",
        "- **跨 6 代模型效率飙升 ~50 倍**：在无人工干预的 24 小时受控自主发现实验中，单位 token 产出的高分线索（4–5 分）随模型能力呈指数级跃升约 **50 倍**；最终 270 篇猜想中约 **75%** 是在切换至更强内部模型（Model 7）后的短短 4 周内发现的（此前 Model 4 运行了 7 周）。",
        "- **多智能体并行缩放**：**100 个 Agent 并行 24 小时**产生的高分发现量，相当于单个 Agent 连续工作约 **2 个月**。",
        "- **99.7% 盲测独立再推导**：在隐藏物种名且禁止查文献的盲测中，直接给予模型原始数据，Model 7 在 **99.7%** 的尝试中独立推导出核心生物学论断。",
        "",
        "---",
        "",
        "## 三、本仓库核心资产一览",
        "",
        "| 资产类别 | 规模与校验状态 | 本地入口 |",
        "|---|---|---|",
        f"| **官方目录快照** | Catalog I: *Genome Gazing*（Revision `{idx['revision']}`，发布于 `{col_body['published']}`） | [`raw/index.json`](./raw/index.json) |",
        f"| **270 篇中英双语猜想页** | **{len(conjecture_rows)} 篇**（**{len(findings_list)}** 篇已验证 Finding + **{len(being_tested_list)}** 篇实验验证中 + **{len(conjecture_rows)-len(findings_list)-len(being_tested_list)}** 篇开放猜想），每篇均含独立中文精译 `README.zh.md`、清洗后英文原版 `README.md` 与原始 `page.json` | [📑 中文总目录 `CATALOG.zh.md`](./CATALOG.zh.md) · [`conjectures/`](./conjectures/) |",
        f"| **1,312 张猜想高清配图** | `270` 张主图 `figure.svg` + `766` 张证据 `.svg` + `6` 张实验/证据 `.png` + `270` 张分享卡 `share.png`（**{total_fig_bytes/(1024*1024):.2f} MB**，**100% SHA-256 校验通过**） | [`datasets/figures_manifest.csv`](./datasets/figures_manifest.csv) |",
        "| **19 张站点编辑插画** | Catalog I 封面、8 章章节主视觉插画、9 张视觉背景图与站点 OG 封面 | [`site/assets/`](./site/assets/) |",
        f"| **结构化数据集（8+1 张表）** | **{len(block_rows):,} 个内容块** · **{len(data_source_rows):,} 个数据来源** · **{len(accession_rows):,} 条公开数据库 Accession** · **{len(reference_rows):,} 条文献引用** · **{len(topic_rows):,} 条多维标签** · **{len(related_rows):,} 条关联图谱边**（全量同步输出 `CSV` / `JSONL` / `Parquet`） | [`datasets/README.md`](./datasets/README.md) |",
        "| **官方 53 页技术论文** | *Scaling agentic discovery reveals anomalous biological phenomena*（5.06 MB PDF + 中文深度精读） | [中文精读](./docs/paper-summary.zh.md) · [PDF 原文](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) |",
        "| **站内官方文档（中英双语）** | About、Methods、`mgdb`（150 亿蛋白 MCP 库）、`VIA-align`、1 亿美元 Grants FAQ 与完整项目条款 | [`docs/README.md`](./docs/README.md) |",
        "",
        "---",
        "",
        '<a id="sec-findings"></a>',
        "## 四、4 项已获湿实验证实的发现（Findings）",
        "",
        "Anthropic 团队对跨越三大战役的 4 项早期猜想直接开展了湿实验验证，**4 项均获阳性实验支持**：",
        "",
        "| 编号 | 所属章节 | 中文标题（直达精译版） | 核心实验验证结果 | 英文原版 |",
        "|---|---|---|---|---|",
    ]
    finding_notes = {
        31: "无细胞体系筛选 24 个 FRIDGE 同源蛋白，4 个特异性切割预测的 8-bp 靶位点双链（11%–>90%），RuvC 活性位点突变或非靶底物使切割降至 ≤4%。",
        33: "在 50 种造礁石珊瑚染色体保守位点发现含内含子的细菌限制酶 Eco29kI 同源物；无细胞测试 12 个同源蛋白，3 个可直接切割 DNA，突变体失活。",
        34: "在 ≥10 个动物门的 Polinton 转座子 DNA 聚合酶中发现内含肽；5 个构建为 SNAP-tag/GFP 报告蛋白的动物内含肽全部在体外完成蛋白质自剪接。",
        32: "破解大肠杆菌 *ebg* 操纵子 50 年未解天然底物之谜：薄层层析证实纯化 EbgA+EbgC 高效水解动物胶原降解产物半乳糖基羟赖氨酸（Gal-Hyl）。",
    }
    for r in findings_list:
        sm = sec_meta[r["section_id"]]
        root_lines.append(
            f"| `#{r['id']}` | 第 {sm['roman']} 章：{sm['title_zh']} | **[{r['title_zh_markdown']}](./{r['local_readme_zh']})** | {finding_notes.get(r['id'], r['card_short_zh'])} | [EN](./{r['local_readme']}) |"
        )

    root_lines.extend([
        "",
        "### 代表性原图速览：Finding #31（FRIDGE 噬菌体短 RNA 引导核酸酶）与 Conjecture #4（候选第 23 种氨基酸）",
        "",
        "| Finding #31：FRIDGE 双向导 8-bp RNA 引导核酸酶 | Conjecture #4：土壤细菌 GAA 编码候选第 23 种氨基酸 |",
        "|---|---|",
        "| [![Finding #31](./conjectures/02-gene-editors/c031/figure.svg)](./conjectures/02-gene-editors/c031/README.zh.md) | [![Conjecture #4](./conjectures/01-genetic-codes/c004/figure.svg)](./conjectures/01-genetic-codes/c004/README.zh.md) |",
        "| [阅读 #31 完整中文版（含湿实验凝胶图） →](./conjectures/02-gene-editors/c031/README.zh.md) | [阅读 #4 完整中文版（含 4 组土壤质谱证据图） →](./conjectures/01-genetic-codes/c004/README.zh.md) |",
        "",
        "---",
        "",
        '<a id="sec-paper6"></a>',
        "## 五、论文重点精讲的 6 大待验证颠覆性猜想",
        "",
        "除上述 4 项已验证 Finding 外，技术论文第 14–18 页重点详述了以下 6 项极具突破性的待验证猜想：",
        "",
        "| 编号 | 章节 | 亮点标题（直达中文精译版） | 核心生物学看点 |",
        "|---|---|---|---|",
    ])
    for pid, short_hl, desc_hl in paper_six:
        r = row_by_id[pid]
        sm = sec_meta[r["section_id"]]
        root_lines.append(
            f"| `#{pid}` | 第 {sm['roman']} 章：{sm['title_zh']} | **[{short_hl}](./{r['local_readme_zh']})** | {desc_hl} |"
        )

    root_lines.extend([
        "",
        "---",
        "",
        f"## 六、正在实验室验证中的 {len(being_tested_list)} 项猜想（Being tested）",
        "",
        "以下 18 项猜想目前正由 Anthropic 内部实验室或合作高校科研团队开展湿实验测试（点击标题直接阅读中文版）：",
        "",
        "<details>",
        f"<summary><strong>展开查看全部 {len(being_tested_list)} 项正在验证中的猜想与测试机构</strong></summary>",
        "",
        "| 编号 | 章节 | 中文标题 | 测试机构 | 英文原版 |",
        "|---|---|---|---|---|",
    ])
    for r in being_tested_list:
        sm = sec_meta[r["section_id"]]
        tg = tester_zh_map.get(r["testing_group"], r["testing_group"] or "验证中")
        root_lines.append(
            f"| `#{r['id']}` | 第 {sm['roman']} 章：{sm['title_zh']} | **[{r['title_zh_markdown']}](./{r['local_readme_zh']})** | {tg} | [EN](./{r['local_readme']}) |"
        )
    root_lines.extend([
        "",
        "</details>",
        "",
        "---",
        "",
        '<a id="sec-chapters"></a>',
        "## 七、八大章节全景导读与直达入口",
        "",
        "Catalog I（*Genome Gazing*）将全部 270 篇猜想划分为 8 个主题章节。点击章节名即可进入该章专属中文导读与完整猜想列表：",
        "",
        "| 章节 | 中文主题与英文原名 | 猜想数 | Finding | 配图数 | 公开 Accession | 核心科学看点 |",
        "|---|---|---:|---:|---:|---:|---|",
    ])
    ch_brief = {
        "genetic-codes": "第 23 种氨基酸、2/4/5/8–16 碱基非常规密码子、单链与新型修饰碱基",
        "gene-editors": "FRIDGE 短 RNA 核酸酶、珊瑚限制酶、*Wolbachia* 碱基编辑器与新型可编程酶",
        "splicing": "1–2 nt 微外显子阵列、跨染色体反式剪接、古菌 mRNA 剪接与大规模 RNA 编辑",
        "central-dogma": "无基因向导 RNA 组装 mRNA、RNase L 切割后再连接翻译、跨界 RNA 编辑修复",
        "genome-rearrangement": "程序性 DNA 消除与重排、非常规染色体末端/复制及染色质演化",
        "mobile-dna": "动物 Polinton 自剪接内含肽、毛霉目巨病毒环状 DNA 群（Ring Swarms）与水平转移",
        "cellular-complexity": "大肠杆菌 *ebg* 50 年天然底物破解、细胞器起源、内共生整合与新代谢通路",
        "animals-and-humans": "鲨鱼 GPR139-like 嗅觉受体、蜂鸟缺失杀伤 T 细胞、人类隐藏新基因与动物生理",
    }
    for s in sections:
        sm = sec_meta[s["id"]]
        s_rows = [row_by_id[i["cid"]] for i in section_entries[s["id"]]]
        n_find = sum(1 for r in s_rows if r["status"] == "finding")
        n_fig = sum(r["num_figures"] for r in s_rows)
        n_acc = sum(r["num_data_accessions"] for r in s_rows)
        root_lines.append(
            f"| 第 {sm['roman']} 章 | **[{sm['title_zh']}](./conjectures/{sm['slug']}/README.md)**<br/><sub>{sm['title']}</sub> | {len(s_rows)} | {n_find} | {n_fig} | {n_acc:,} | {ch_brief[sm['id']]} |"
        )

    root_lines.extend([
        "",
        "---",
        "",
        "## 八、物种、研究主题与 10,962 条公共数据库分布全景",
        "",
        "### 1. 物种覆盖（10 大生物类群，一篇猜想可跨多个物种）",
        "",
        "| 生物类群 | 猜想数 | 占比分布 |",
        "|---|---:|---|",
    ])
    for org, cnt in org_counts.most_common():
        root_lines.append(f"| **{ORGANISM_ZH[org]}**（`{org}`） | {cnt} | `{bar_chart(cnt, max_org_cnt)}` ({cnt/len(conjecture_rows)*100:.1f}%) |")

    root_lines.extend([
        "",
        "### 2. 高频研究主题（Top 10 / 17 大官方主题）",
        "",
        "| 研究主题 | 猜想数 | 占比分布 |",
        "|---|---:|---|",
    ])
    for top, cnt in top_counts.most_common(10):
        root_lines.append(f"| **{TOPIC_ZH[top]}**（`{top}`） | {cnt} | `{bar_chart(cnt, max_top_cnt)}` ({cnt/len(conjecture_rows)*100:.1f}%) |")

    root_lines.extend([
        "",
        "### 3. 数据模态与上游公共生物数据库（Top 12 / 27 类数据库）",
        "",
        "**数据模态覆盖**：" + " · ".join(f"{MODALITY_ZH[k]} (`{v}`)" for k, v in mod_counts.most_common()),
        "",
        "| 公共生物数据库 | 中文说明 | Accession 条目数 |",
        "|---|---|---:|",
    ])
    for cat, cnt in db_cat_counts.most_common(12):
        root_lines.append(f"| `{cat}` | {DB_CAT_ZH.get(cat, cat)} | **{cnt:,}** |")
    root_lines.extend([
        "",
        f"<sub>完整 27 类数据库明细与字段字典见 [`datasets/README.md`](./datasets/README.md)。</sub>",
        "",
        "---",
        "",
        "## 九、本仓库的排版清洗与双语阅读优化",
        "",
        "原始网站为动态单页应用（SPA），若直接导出 JSON/Markdown 存在上百行垂直 Accession 刷屏、平铺 `[1][2]` 引用无法点击、方法学长段落与核心结论混排、中文语境下斜体拉丁学名星号渲染失败等问题。本仓库在保持 **100% 信息零丢失**的前提下，对全部 270 篇猜想的中英文页面完成了 6 项系统清洗：",
        "",
        "1. **独立中文全文精译（`README.zh.md`）+ 顶栏双语秒切**：每篇猜想同时提供完整学术中文版（`README.zh.md`）与清洗后英文原版（`README.md`），顶部提供首页 / 总目录 / 章节 / 中英文切换 / 官网原页五合一导航与页内锚点快速跳转。",
        "2. **正文引文可点击跳转**：全部 1,223 个含文献引用的区块均将原始 `[1][2]` 清洗为上标锚点 <sup>[[1]](#ref-1)</sup>，并在参考文献条目自动注入 `<a id=\"ref-N\"></a>`，点击即跳。",
        "3. **局限性醒目高亮**：全部 1,074 处 `Limitations` 自动抽离为引用块（`> **局限性与注意事项（Limitations）**：...`），让读者一眼区分“核心证据”与“已知局限”。",
        "4. **方法细节按需折叠**：全部 1,073 处 `Data / Inputs / Method / Outputs` 冗长参数列表收纳至可展开的 `<details>` 折叠面板，正文主线更连贯，需要复现细节时一键展开。",
        "5. **超长 Accession 列表压缩整理**：针对多达 162 行的垂直 Accession 链接列表，8 条以内转为单行紧凑胶囊链接，超过 8 条则展示前 6 条并折叠完整列表，大幅降低翻页疲劳且保留全部 10,962 条可点击链接。",
        "6. **中文拉丁学名斜体规范化**：自动将紧贴中文标点的 `*Solirubrobacterales*` 等学名转为 HTML `<i>Solirubrobacterales</i>`，彻底杜绝 GitHub 渲染出裸露星号。",
        "",
        "---",
        "",
        "## 十、配套官方工具与仓库目录结构",
        "",
        "### 官方配套科研工具",
        "",
        "- **`mgdb`（超 150 亿蛋白与 DNA 数据库 MCP 连接器）**：支持在 Claude / Claude Code 中接入 `https://mgdb.mcp.claude.com/mcp`，提供基于 MMseqs2 序列检索、Foldseek 三维结构检索与基因邻域查看。[中文完整文档 →](./docs/mgdb.zh.md)",
        "- **`VIA-align`（Apache 2.0 开源蛋白结构比对引擎）**：Linux 命令行工具，较 DALI 快约 380 倍，可跨百万结构发现远缘共享结构域。[GitHub 仓库 ↗](https://github.com/anthropics/via-align) · [中文完整文档 →](./docs/via-align.zh.md)",
        "",
        "### 仓库目录结构",
        "",
        "```text",
        "claude-conjectures/",
        "├── README.md                              # 本页：中文深度导读、论文亮点、8 章总览与统计全景",
        "├── CATALOG.zh.md                          # 单页可 Ctrl+F 检索的全部 270 篇猜想中文总目录",
        "├── ATTRIBUTION.md                         # 来源归属、上游公共生物数据库致谢与许可说明",
        "├── conjectures/                           # 全部 270 篇猜想（按官方 8 大章节分目录存放）",
        "│   ├── 01-genetic-codes/                  # 第 I 章（44 篇）含中文章节导读 README.md",
        "│   │   ├── README.md                      # 本章导读 + 全部猜想中英双语索引表",
        "│   │   └── c004/                          # 单篇猜想目录示例",
        "│   │       ├── README.zh.md               # 独立完整中文精译版（图文混排 + 清洗排版）",
        "│   │       ├── README.md                  # 清洗后的英文原版（中英文顶部一键互切）",
        "│   │       ├── page.json                  # 官网原始规范 JSON 快照",
        "│   │       ├── figure.svg                 # 概览主图（SHA-256 已校验）",
        "│   │       ├── share.png                  # 官方分享预览卡（SHA-256 已校验）",
        "│   │       └── figures/                   # 全部证据/实验配图（SHA-256 已校验）",
        "│   ├── 02-gene-editors/                   # 第 II 章（60 篇，含 Finding #31、#33）",
        "│   ├── 03-splicing/                       # 第 III 章（43 篇）",
        "│   ├── 04-central-dogma/                  # 第 IV 章（3 篇）",
        "│   ├── 05-genome-rearrangement/           # 第 V 章（33 篇）",
        "│   ├── 06-mobile-dna/                     # 第 VI 章（33 篇，含 Finding #34）",
        "│   ├── 07-cellular-complexity/            # 第 VII 章（33 篇，含 Finding #32）",
        "│   └── 08-animals-and-humans/             # 第 VIII 章（21 篇）",
        "├── datasets/                              # 全套分析就绪数据集（CSV / JSONL / Parquet）",
        "│   ├── README.md                          # 中文数据字典与 Python / DuckDB 实战代码",
        "│   ├── conjectures.{csv,jsonl,json,parquet}  # 270 篇中英双语主表",
        "│   ├── translations_zh.jsonl              # 270 篇完整中文精译结构化语料",
        "│   ├── blocks.{csv,jsonl,parquet}         # 4,169 个原始结构化内容块",
        "│   ├── data_sources.{csv,jsonl,parquet}   # 1,711 个数据来源区块",
        "│   ├── data_accessions.{csv,jsonl,parquet}# 10,962 条公共生物数据库 Accession 明细",
        "│   ├── references.{csv,jsonl,parquet}     # 3,686 条解析后文献引用（含 DOI）",
        "│   ├── figures_manifest.{csv,jsonl,json,parquet} # 1,312 张配图 SHA-256 清单",
        "│   ├── topics_index.{csv,jsonl,parquet}   # 5,304 条多维分类标签",
        "│   └── related_graph.{csv,jsonl,parquet}  # 1,080 条猜想关联图谱边",
        "├── docs/                                  # 站内官方文档（中文精译 + 英文原版 + 论文精读）",
        "│   ├── README.md                          # 文档中文导航目录",
        "│   ├── paper-summary.zh.md                # 53 页官方技术论文中文深度导读",
        "│   ├── about.{zh.md,md}                   # 关于 Claude Conjectures",
        "│   ├── methods.{zh.md,md}                 # 方法与工具总览",
        "│   ├── mgdb.{zh.md,md}                    # mgdb MCP 数据库完整说明与许可",
        "│   ├── via-align.{zh.md,md}               # VIA-align 结构比对工具说明",
        "│   ├── grants-faq.{zh.md,md}              # 1 亿美元资助计划 FAQ",
        "│   └── grant-terms.md                     # Exploration Grant Program Terms 完整法律条款",
        "├── paper/                                 # 官方 53 页技术论文 PDF",
        "│   └── scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf",
        "├── site/assets/                           # 19 张官方编辑插画（封面、8 章插画、背景装饰）",
        "├── raw/                                   # 官网原始 index.json、rss.xml、sitemap.xml",
        "└── scripts/                               # 可复现同步与归档构建脚本",
        "    ├── sync_from_site.py                  # 从官网增量拉取并做 SHA-256 校验",
        "    └── build_archive.py                   # 自动生成全部清洗后中英页面与多格式数据集",
        "```",
        "",
        "---",
        "",
        "## 十一、数据快速调用示例（Python）",
        "",
        "```python",
        "import pandas as pd",
        "",
        "# 读取 270 篇中英双语猜想总表与 10,962 条公共生物数据 Accession",
        "conjs = pd.read_parquet('datasets/conjectures.parquet')",
        "accs  = pd.read_parquet('datasets/data_accessions.parquet')",
        "",
        "# 搜索标题或摘要包含“氨基酸”或“核酸酶”的猜想",
        "hits = conjs[conjs['title_zh'].str.contains('氨基酸|核酸酶', na=False)]",
        "print(hits[['id', 'display_status_zh', 'title_zh', 'local_readme_zh']])",
        "```",
        "",
        "---",
        "",
        "## 十二、来源声明、上游致谢与标准引用",
        "",
        "本仓库中所有猜想文本、科学配图、站内文档与 53 页技术论文均源自 **Anthropic Claude Conjectures**（https://conjectures.claude.com）。本仓库为面向科研检索、离线阅读与生信分析的独立非官方中文整理与结构化数据集归档（与 Anthropic PBC 无隶属或背书关系）。完整上游公共生物数据库（NCBI、ENA、DOE JGI、GTDB、UniProt、AlphaFold DB、RCSB PDB、ESM Atlas、BFVD、CATH、Pfam、Rfam 等）归属与许可详情见 [`ATTRIBUTION.md`](./ATTRIBUTION.md) 与 [`docs/mgdb.zh.md`](./docs/mgdb.zh.md)。",
        "",
        "引用具体猜想时，请直接使用每篇猜想页面底部附带的官方标准 BibTeX；引用整体方法与技术报告请使用：",
        "",
        "```bibtex",
        "@article{yoon2026conjectures,",
        "  author  = {Yoon, Peter H. and Kallenbach, Jonah and Peng, Tianyi and Molina, Raul S. and Chai, Chew and Chen, Anqi and Lorenz, Alex and Athukoralage, Januka S. and Yin, Peter and Blum, Jacob A. and Doughty, Benjamin R. and Richman, Ethan B. and Moss, Eli L. and Maeder, Morgan L. and Hsu, Jonathan and Grue, Katherine and Rizvi, Ammar and Kauderer-Abrams, Eric and Durrant, Matthew G. and Perry, Nicholas T.},",
        "  title   = {Scaling agentic discovery reveals anomalous biological phenomena},",
        "  journal = {Anthropic Technical Report},",
        "  year    = {2026},",
        "  url     = {https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena}",
        "}",
        "```",
        "",
    ])
    (REPO_DIR / "README.md").write_text("\n".join(root_lines), encoding="utf-8")

    print("=== BUILD SUMMARY (v2 BILINGUAL + CLEANED) ===")
    print(f"Conjectures built (EN):  {len(conjecture_rows)}")
    print(f"Conjectures built (ZH):  {zh_built_count}")
    print(f"  - Findings:            {len(findings_list)}")
    print(f"  - Being tested:        {len(being_tested_list)}")
    print(f"Blocks exported:         {len(block_rows)}")
    print(f"Data sources exported:   {len(data_source_rows)}")
    print(f"Accessions exported:     {len(accession_rows)}")
    print(f"References exported:     {len(reference_rows)}")
    print(f"Figures verified:        {len(figure_rows)} ({total_fig_bytes/(1024*1024):.2f} MB)")
    print(f"Topic rows exported:     {len(topic_rows)}")
    print(f"Related edges:           {len(related_rows)}")


if __name__ == "__main__":
    main()
