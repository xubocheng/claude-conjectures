#!/usr/bin/env python3
"""
Build the structured Claude Conjectures archive, per-conjecture Markdown pages,
per-chapter catalogs, and analysis-ready datasets (CSV / JSONL / Parquet)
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
SITE_ASSETS_DIR = REPO_DIR / "site" / "assets"

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII"}

ORGANISMS = [
    "Bacteria",
    "Archaea",
    "Phages",
    "Eukaryotic viruses",
    "Protists and algae",
    "Fungi",
    "Plants",
    "Invertebrates",
    "Vertebrates",
    "Humans",
]
RESEARCH_TOPICS = [
    "RNA editing",
    "RNA processing",
    "Code and translation",
    "Gene regulation",
    "DNA modification",
    "Genome rearrangement",
    "Chromosome biology",
    "RNA-guided systems",
    "DNA/RNA binding",
    "Mobile elements",
    "Horizontal transfer",
    "Gene evolution",
    "Immunity and defense",
    "Organelles and symbiosis",
    "Enzymes and metabolism",
    "Protein structure",
    "Signaling and physiology",
]
BROAD_AND_MODALITIES = [
    "Animals",
    "Human biology",
    "Plants and algae",
    "Microbes",
    "Evolution",
    "Genes and RNA",
    "Proteins",
    "Metabolism",
    "Genomes",
    "RNA reads",
    "Protein databases",
    "Structures",
    "DNA reads",
    "Mass spectra",
    "Ribosome profiling",
    "Single-cell data",
    "Human genetics",
]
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
DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s\)\]>\"',;]+)")


def strip_md_italics(text: str) -> str:
    return text.replace("*", "")


def bibtex_escape(title: str) -> str:
    plain = strip_md_italics(title)
    plain = re.sub(r"[\\{}]", "", plain)
    plain = re.sub(r"([%&_#$])", r"\\\1", plain)
    plain = re.sub(r"([\^~])", r"\\\1{}", plain)
    return plain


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
    if accession.startswith("PF"):
        return "www.ebi.ac.uk", "Pfam"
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


def parse_references(cid: int, md: str) -> list[dict]:
    refs = []
    # Split on numbered items at line starts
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


def split_data_heading(heading: str) -> tuple[str, str]:
    # Matches site sf() helper: optional " · database" or "(database)" style
    return heading.strip(), ""


def plural(n: int, singular: str, plural_form: str | None = None) -> str:
    return f"{n} {singular if n == 1 else (plural_form or singular + 's')}"


def format_bytes(n: int) -> str:
    if n >= 1024 * 1024:
        return f"{n / (1024 * 1024):.2f} MB"
    if n >= 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n} B"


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
            "artwork": f"site/assets/chapter-{s['order']:02d}-{s['id']}.webp",
        }
        for s in sections
    }

    conjs = idx["conjectures"]
    max_id = max(int(c["id"]) for c in conjs)
    id_width = max(3, len(str(max_id)))

    # Map id -> lookup info for cross-links
    entry_lookup: dict[str, dict] = {}
    section_entries: dict[str, list[dict]] = defaultdict(list)
    for c in conjs:
        cid = str(c["id"])
        sm = sec_meta[c["section"]]
        c_slug = f"c{int(cid):0{id_width}d}"
        info = {
            "entry": c,
            "cid": int(cid),
            "cid_str": cid,
            "c_slug": c_slug,
            "sec": sm,
            "rel_dir": f"conjectures/{sm['slug']}/{c_slug}",
            "abs_dir": CONJ_ROOT / sm["slug"] / c_slug,
            "official_url": f"{BASE_URL}/{col_body['address']}/{cid}",
        }
        entry_lookup[cid] = info
        section_entries[c["section"]].append(info)

    # Master dataset tables
    conjecture_rows: list[dict] = []
    block_rows: list[dict] = []
    data_source_rows: list[dict] = []
    accession_rows: list[dict] = []
    reference_rows: list[dict] = []
    figure_rows: list[dict] = []
    topic_rows: list[dict] = []
    related_rows: list[dict] = []

    # Process every conjecture in canonical chapter + catalog order
    ordered_infos = []
    for s in sections:
        ordered_infos.extend(section_entries[s["id"]])

    for catalog_rank, info in enumerate(ordered_infos, 1):
        c = info["entry"]
        cid = info["cid"]
        cid_str = info["cid_str"]
        sm = info["sec"]
        c_dir = info["abs_dir"]
        page_path = c_dir / "page.json"
        page = json.loads(page_path.read_text(encoding="utf-8"))
        body = page["body"]
        blocks = body.get("blocks", [])
        files = page.get("files", [])

        # Verify local figure files & build per-conjecture file table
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

        # Classify topics into official facets
        raw_topics = body.get("topics", c.get("topics", []))
        organisms = [t for t in raw_topics if t in ORGANISM_SET]
        research_topics = [t for t in raw_topics if t in TOPIC_SET]
        modalities = [t for t in raw_topics if t in MODALITY_SET]
        tools_used = [t for t in raw_topics if t in TOOL_SET]
        keywords = [t for t in raw_topics if t not in ORGANISM_SET and t not in TOPIC_SET and t not in MODALITY_SET and t not in TOOL_SET]

        for t in raw_topics:
            if t in ORGANISM_SET:
                ft = "organism"
            elif t in TOPIC_SET:
                ft = "topic"
            elif t in MODALITY_SET:
                ft = "modality"
            elif t in TOOL_SET:
                ft = "tool"
            else:
                ft = "keyword"
            topic_rows.append({
                "conjecture_id": cid,
                "section_id": sm["id"],
                "tag": t,
                "facet_type": ft,
            })

        related_ids = [str(r) for r in body.get("related", [])]
        for rid in related_ids:
            related_rows.append({
                "source_id": cid,
                "target_id": int(rid),
            })

        # Parse blocks
        sig_md = ""
        sum_md = ""
        outcome_md = ""
        disclosure_md = ""
        ev_count = 0
        val_count = 0
        dat_blocks = []
        conj_ref_count = 0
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
            elif lbl == "disclosure":
                disclosure_md = md
            elif lbl == "evidence":
                ev_count += 1
            elif lbl == "validation":
                val_count += 1
            elif lbl == "references":
                parsed_refs = parse_references(cid, md)
                conj_ref_count += len(parsed_refs)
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
                # Also extract bare bioinformatics accessions (from tables or plain text!)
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

        # Determine display status
        raw_status = c["status"]
        being_tested = bool(c.get("is_work_active")) or ("being tested" in outcome_md.lower())
        if raw_status == "finding":
            display_status = "Experimentally supported finding"
            status_badge = "Finding (Validated)"
        elif raw_status == "refuted":
            display_status = "Refuted"
            status_badge = "Refuted"
        elif being_tested:
            display_status = "Conjecture (Being tested)"
            status_badge = "Being tested"
        else:
            display_status = "Conjecture"
            status_badge = "Conjecture"

        non_ack_data_count = sum(1 for b in dat_blocks if (b.get("heading") or "").strip().lower() != "acknowledgment")

        # Build conjecture master row
        conjecture_rows.append({
            "catalog_rank": catalog_rank,
            "id": cid,
            "slug": info["c_slug"],
            "status": raw_status,
            "display_status": display_status,
            "being_tested": being_tested,
            "collection_id": col["id"],
            "collection_title": col_body["title"],
            "section_order": sm["order"],
            "section_id": sm["id"],
            "section_title": sm["title"],
            "version": page["version"],
            "first_released_at": c.get("first_released_at", ""),
            "released_at": page.get("released_at", ""),
            "title_markdown": body["title"],
            "title": strip_md_italics(body["title"]),
            "card_short": body["card"]["short"],
            "card_text_markdown": body["card"]["text"],
            "card_text": strip_md_italics(body["card"]["text"]),
            "significance_markdown": sig_md,
            "summary_markdown": sum_md,
            "outcome_markdown": outcome_md,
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
            "num_figures": sum(1 for fr in file_records if fr["file_kind"] != "share_card"),
            "num_files_total": len(file_records),
            "num_references": conj_ref_count,
            "num_data_sources": non_ack_data_count,
            "num_data_accessions": conj_acc_count,
            "has_disclosure": bool(disclosure_md),
            "uses_mgdb": "mgdb" in tools_used,
            "uses_via_align": "via-align" in tools_used,
            "official_url": info["official_url"],
            "local_readme": f"{info['rel_dir']}/README.md",
            "local_json": f"{info['rel_dir']}/page.json",
            "hero_figure": f"{info['rel_dir']}/figure.svg",
            "share_image": f"{info['rel_dir']}/share.png",
            "content_sha256": page.get("content_sha256", ""),
        })

        # Write per-conjecture README.md
        year = (page.get("released_at") or "2026")[:4]
        plain_title = strip_md_italics(body["title"])
        ver_num = page["version"]
        heading_prefix = "Finding" if raw_status == "finding" else "Conjecture"

        md_lines = [
            f"[← Claude Conjectures](../../../README.md) · [Chapter {sm['roman']}: {sm['title']}](../README.md) · [Official Page ↗]({info['official_url']})",
            "",
            f"# {heading_prefix} #{cid}: {body['title']}",
            "",
            f"> **{body['card']['short']}** — {body['card']['text']}",
            "",
            "| Field | Value |",
            "|---|---|",
            f"| **ID** | `#{cid}` (`{info['c_slug']}`) |",
            f"| **Status** | {display_status} |",
            f"| **Catalog & Chapter** | Catalog I: *Genome Gazing* — Chapter {sm['roman']}: {sm['title']} |",
            f"| **Version & Release** | `v{ver_num}` (first released `{c.get('first_released_at', '')[:10]}`, page updated `{page.get('released_at', '')[:10]}`) |",
            f"| **Organisms** | {', '.join(organisms) if organisms else '—'} |",
            f"| **Topics** | {', '.join(research_topics) if research_topics else '—'} |",
            f"| **Data Modalities** | {', '.join(modalities) if modalities else '—'} |",
            f"| **Tools** | {', '.join(tools_used) if tools_used else '—'} |",
            f"| **Keywords** | {', '.join(keywords) if keywords else '—'} |",
            f"| **Evidence / Figures / Data Sources** | {plural(ev_count, 'evidence block')} · {plural(sum(1 for fr in file_records if fr['file_kind'] != 'share_card'), 'figure')} · {plural(non_ack_data_count, 'data source')} ({plural(conj_acc_count, 'accession')}) · {plural(conj_ref_count, 'reference')} |",
            f"| **Canonical Files** | [`page.json`](./page.json) · [`figure.svg`](./figure.svg) · [`share.png`](./share.png) |",
            "",
        ]

        # Group and render blocks cleanly in canonical order
        ev_idx = 0
        ev_header_done = False
        val_header_done = False
        dat_header_done = False

        for b in blocks:
            lbl = b.get("label", "")
            hd = (b.get("heading") or "").strip()
            bmd = (b.get("markdown") or "").strip()

            if lbl == "outcome":
                md_lines.extend(["## Outcome / Status", "", bmd, ""])
            elif lbl == "significance":
                sig_title = "Significance if it had been true" if raw_status == "refuted" else "Significance if true"
                md_lines.extend([f"## {sig_title}", "", bmd, ""])
            elif lbl == "summary":
                md_lines.extend(["## Summary", "", bmd, ""])
            elif lbl == "figure":
                md_lines.extend(["## Overview Figure", "", bmd, ""])
            elif lbl == "evidence":
                if not ev_header_done:
                    md_lines.extend(["## Computational Evidence", ""])
                    ev_header_done = True
                ev_idx += 1
                md_lines.extend([f"### Evidence {ev_idx}: {hd}" if hd else f"### Evidence {ev_idx}", "", bmd, ""])
            elif lbl == "validation":
                if not val_header_done:
                    md_lines.extend(["## Experimental Validation", ""])
                    val_header_done = True
                md_lines.extend([f"### {hd}" if hd else "### Experimental evidence", "", bmd, ""])
            elif lbl == "questions":
                md_lines.extend([f"## {hd or 'Potential follow-ups'}", "", bmd, ""])
            elif lbl == "references":
                md_lines.extend(["## References", "", bmd, ""])
            elif lbl == "data":
                if not dat_header_done:
                    md_lines.extend(["## Data Sources & Public Accessions", ""])
                    dat_header_done = True
                md_lines.extend([f"### {hd or 'Data Source'}", "", bmd, ""])
            elif lbl == "disclosure":
                md_lines.extend([f"## {hd or 'Disclosure'}", "", bmd, ""])
            else:
                md_lines.extend([f"## {hd or lbl.title()}", "", bmd, ""])

        # Related conjectures
        if related_ids:
            md_lines.extend(["## Related Conjectures", ""])
            for rid in related_ids:
                rinfo = entry_lookup.get(rid)
                if rinfo:
                    rel_link = f"../../{rinfo['sec']['slug']}/{rinfo['c_slug']}/README.md"
                    md_lines.append(
                        f"- [#{rinfo['cid']} — {rinfo['entry']['title']}]({rel_link}) *(Chapter {rinfo['sec']['roman']}: {rinfo['sec']['title']})*"
                    )
                else:
                    md_lines.append(f"- [Conjecture #{rid}]({BASE_URL}/{col_body['address']}/{rid})")
            md_lines.append("")

        # Local verified assets table
        md_lines.extend([
            "## Local Assets (SHA-256 Verified)",
            "",
            "| File | Kind | Size | SHA-256 |",
            "|---|---|---:|---|",
        ])
        for fr in sorted(file_records, key=lambda x: (0 if x["file_name"] == "figure.svg" else (2 if x["file_name"] == "share.png" else 1), x["file_name"])):
            md_lines.append(
                f"| [`{fr['file_name']}`](./{fr['file_name']}) | `{fr['file_kind']}` | {format_bytes(fr['bytes'])} | `{fr['sha256'][:16]}…` |"
            )
        md_lines.append("")

        # Citation section (exact official format from conjectures.claude.com)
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
        md_lines.extend([
            "## Citation",
            "",
            f"Claude ({year}). *{plain_title}* (Version {ver_num}). Claude Conjectures, Anthropic. {info['official_url']}",
            "",
            "```bibtex",
            bib,
            "```",
            "",
        ])

        (c_dir / "README.md").write_text("\n".join(md_lines), encoding="utf-8")

    # Build per-chapter README.md files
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
            f"[← Back to Claude Conjectures Catalog](../../README.md) · [Official Chapter Page ↗]({BASE_URL}/{col_body['address']}/{sm['id']})",
            "",
            f"# Chapter {sm['roman']}: {sm['title']}",
            "",
            f"![Chapter {sm['roman']}: {sm['title']}](../../{sm['artwork']})",
            "",
            f"- **Conjectures in this chapter:** {len(s_rows)} ({n_findings} experimentally supported findings, {n_testing} currently being tested)",
            f"- **Figures archived:** {n_figs} SVG/PNG figures (+ {len(s_rows)} preview cards)",
            f"- **Linked public dataset accessions:** {n_acc:,}",
            f"- **Top organisms:** {', '.join(f'{k} ({v})' for k, v in top_orgs) if top_orgs else '—'}",
            f"- **Top topics:** {', '.join(f'{k} ({v})' for k, v in top_tops) if top_tops else '—'}",
            "",
            "## Conjectures",
            "",
            "| # | ID | Status | Title & Card Summary | Figures | Data Sources | Official |",
            "|---:|---|---|---|---:|---:|---|",
        ]
        for local_idx, r in enumerate(s_rows, 1):
            badge = "**Finding**" if r["status"] == "finding" else ("*Being tested*" if r["being_tested"] else "Conjecture")
            title_cell = f"**[{r['title_markdown']}](./{r['slug']}/README.md)**<br/><sub>{r['card_short']}</sub>"
            ch_lines.append(
                f"| {local_idx} | [`#{r['id']}`](./{r['slug']}/README.md) | {badge} | {title_cell} | {r['num_figures']} | {r['num_data_sources']} ({r['num_data_accessions']}) | [↗]({r['official_url']}) |"
            )
        ch_lines.append("")
        (CONJ_ROOT / sm["slug"] / "README.md").write_text("\n".join(ch_lines), encoding="utf-8")

    # Write ALL structured datasets (CSV, JSONL, Parquet)
    def export_table(name: str, rows: list[dict], csv_cols: list[str] | None = None, write_json_array: bool = False):
        if not rows:
            return
        cols = csv_cols or list(rows[0].keys())
        write_csv(DATASETS_DIR / f"{name}.csv", rows, cols)
        write_jsonl(DATASETS_DIR / f"{name}.jsonl", rows)
        if write_json_array:
            (DATASETS_DIR / f"{name}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        # Parquet via pandas/pyarrow (preserve native list columns where applicable!)
        df = pd.DataFrame(rows)
        df.to_parquet(DATASETS_DIR / f"{name}.parquet", index=False)

    conj_csv_cols = [
        "catalog_rank", "id", "slug", "status", "display_status", "being_tested",
        "collection_id", "collection_title", "section_order", "section_id", "section_title",
        "version", "first_released_at", "released_at", "title", "title_markdown",
        "card_short", "card_text", "organisms", "research_topics", "data_modalities",
        "tools_used", "keywords", "related_ids", "num_blocks", "num_evidence_blocks",
        "num_validation_blocks", "num_figures", "num_files_total", "num_references",
        "num_data_sources", "num_data_accessions", "has_disclosure", "uses_mgdb",
        "uses_via_align", "official_url", "local_readme", "local_json",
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

    # Compute rich stats for datasets/README.md and root README.md
    total_fig_bytes = sum(fr["bytes"] for fr in figure_rows)
    db_cat_counts = Counter(r["database_category"] for r in accession_rows)
    org_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "organism")
    top_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "topic")
    mod_counts = Counter(r["tag"] for r in topic_rows if r["facet_type"] == "modality")
    findings_list = [r for r in conjecture_rows if r["status"] == "finding"]
    being_tested_list = [r for r in conjecture_rows if r["being_tested"] and r["status"] != "finding"]

    # Write datasets/README.md
    ds_readme = [
        "# Claude Conjectures — Structured Datasets",
        "",
        "All tables in this directory are derived deterministically from the canonical JSON snapshots (`raw/index.json` and `conjectures/<chapter>/c<id>/page.json`) archived from [conjectures.claude.com](https://conjectures.claude.com).",
        "",
        "Every core table is provided in **CSV** (universal spreadsheet/script access), **JSONL** (streaming / LLM pipelines), and **Parquet** (fast columnar analytics with `pandas`, `polars`, `duckdb`, or Hugging Face `datasets`).",
        "",
        "## Table Inventory",
        "",
        "| Table | Rows | Formats | Description |",
        "|---|---:|---|---|",
        f"| `conjectures` | {len(conjecture_rows):,} | `.csv`, `.jsonl`, `.json`, `.parquet` | Master catalog of all 270 conjectures (metadata, faceted tags, counts, full summary/significance in JSONL/Parquet, local file paths) |",
        f"| `blocks` | {len(block_rows):,} | `.csv`, `.jsonl`, `.parquet` | Every structured Markdown block (`significance`, `summary`, `figure`, `evidence`, `validation`, `outcome`, `questions`, `references`, `data`, `disclosure`) |",
        f"| `data_sources` | {len(data_source_rows):,} | `.csv`, `.jsonl`, `.parquet` | All 1,711 data-source & acknowledgment entries across the 270 conjectures |",
        f"| `data_accessions` | {len(accession_rows):,} | `.csv`, `.jsonl`, `.parquet` | Every linked & table-extracted public biological accession (NCBI BioProject/SRA/Genome/Protein, ENA, PRIDE, PDB, UniProt, JGI IMG, AlphaFold, Rfam, Ensembl, etc.) |",
        f"| `references` | {len(reference_rows):,} | `.csv`, `.jsonl`, `.parquet` | Parsed numbered literature citations with extracted DOIs and URLs |",
        f"| `figures_manifest` | {len(figure_rows):,} | `.csv`, `.jsonl`, `.json`, `.parquet` | SHA-256 verified manifest of all 1,312 SVG/PNG figures and preview cards ({total_fig_bytes / (1024*1024):.2f} MB) |",
        f"| `topics_index` | {len(topic_rows):,} | `.csv`, `.jsonl`, `.parquet` | Long-format `(conjecture_id, tag, facet_type)` table using Anthropic's official taxonomy (`organism`, `topic`, `modality`, `tool`, `keyword`) |",
        f"| `related_graph` | {len(related_rows):,} | `.csv`, `.jsonl`, `.parquet` | Directed `(source_id, target_id)` cross-reference graph between related conjectures |",
        "",
        "## Public Biological Database Accessions Breakdown",
        "",
        "| Database Category | Accession Mentions |",
        "|---|---:|",
    ]
    for cat, cnt in db_cat_counts.most_common():
        ds_readme.append(f"| {cat} | {cnt:,} |")
    ds_readme.extend([
        "",
        "## Quick Start (Python)",
        "",
        "```python",
        "import pandas as pd",
        "",
        "conjs = pd.read_parquet('datasets/conjectures.parquet')",
        "accs = pd.read_parquet('datasets/data_accessions.parquet')",
        "refs = pd.read_parquet('datasets/references.parquet')",
        "",
        "# 1. Inspect the 4 experimentally validated findings",
        "print(conjs[conjs['status'] == 'finding'][['id', 'section_id', 'title']])",
        "",
        "# 2. Find all PDB structures or BioProjects for gene-editor conjectures",
        "ge_pdb = accs[(accs['section_id'] == 'gene-editors') & (accs['database_category'] == 'RCSB PDB')]",
        "print(ge_pdb[['conjecture_id', 'accession', 'url']].head(10))",
        "```",
        "",
    ])
    (DATASETS_DIR / "README.md").write_text("\n".join(ds_readme), encoding="utf-8")

    # Write top-level README.md
    root_lines = [
        "# Claude Conjectures — Complete Structured Archive & Dataset",
        "",
        "![Claude Conjectures: Catalog I — Genome Gazing](./site/assets/og-site.jpg)",
        "",
        "> **Complete, SHA-256 verified open-science mirror & structured dataset of Anthropic's [Claude Conjectures](https://conjectures.claude.com) (Catalog I: *Genome Gazing*, released December 17, 2026).**",
        ">",
        f"> **Anthropic Claude Conjectures（Catalog I: *Genome Gazing*）完整中文/英文双语导航仓库**：系统整理全部 **{len(conjecture_rows)} 个生物学猜想**（含 **{len(findings_list)} 个已实验验证的 Finding** 与 **{len(being_tested_list)} 个正在实验验证中的猜想**）的**完整原文、{len(figure_rows):,} 张高清 SVG/PNG 配图、{len(block_rows):,} 个结构化内容块、{len(data_source_rows):,} 个数据来源区块、{len(accession_rows):,} 条公共生物数据库 Accession、{len(reference_rows):,} 条文献引用、官方 53 页方法论文 PDF 以及站内全部方法/工具/资助文档**，并提供即开即用的 `CSV` / `JSONL` / `Parquet` 数据集。",
        "",
        "---",
        "",
        "## Archive Snapshot at a Glance / 核心资产一览",
        "",
        "| Metric | Count / Details | Local Path |",
        "|---|---|---|",
        f"| **Catalog** | Catalog I: *Genome Gazing* (Revision `{idx['revision']}`, Published `{col_body['published']}`) | [`raw/index.json`](./raw/index.json) |",
        f"| **Total Conjectures** | **{len(conjecture_rows)}** ({len(findings_list)} experimentally supported *Findings*, {len(being_tested_list)} *Being tested*, {len(conjecture_rows) - len(findings_list) - len(being_tested_list)} open *Conjectures*) | [`conjectures/`](./conjectures/) |",
        f"| **Conjecture Figures & Cards** | **{len(figure_rows):,} files** (`270` hero `figure.svg` + `766` evidence `.svg` + `6` evidence `.png` + `270` `share.png`, **{total_fig_bytes/(1024*1024):.2f} MB**, 100% SHA-256 verified) | [`datasets/figures_manifest.csv`](./datasets/figures_manifest.csv) |",
        f"| **Site Editorial Artworks** | **19 files** (catalog cover, 8 chapter illustrations, 9 visual motifs, OG card) | [`site/assets/`](./site/assets/) |",
        f"| **Structured Content Blocks** | **{len(block_rows):,} blocks** (`significance`, `summary`, `figure`, `evidence`, `validation`, `outcome`, `questions`, `references`, `data`, `disclosure`) | [`datasets/blocks.parquet`](./datasets/blocks.parquet) |",
        f"| **Public Dataset Accessions** | **{len(accession_rows):,} extracted accessions** across **{len(data_source_rows):,} data blocks** (NCBI BioProject/SRA/Genome/Protein, ENA, PRIDE, RCSB PDB, UniProt, JGI IMG, AlphaFold DB, Rfam, Ensembl, etc.) | [`datasets/data_accessions.csv`](./datasets/data_accessions.csv) |",
        f"| **Literature References** | **{len(reference_rows):,} parsed citations** with DOIs & links | [`datasets/references.csv`](./datasets/references.csv) |",
        "| **Technical Methods Paper** | *Scaling agentic discovery reveals anomalous biological phenomena* (Yoon et al., Anthropic, 53 pages, 5.06 MB) | [`paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf`](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf) |",
        "| **Site Docs & Tools** | About, Methods, `mgdb` MCP Connector, `VIA-align`, Grants FAQ, Grant Program Terms | [`docs/`](./docs/) |",
        "",
        "---",
        "",
        "## Catalog I: *Genome Gazing* — 8 Chapters / 八大章节导航",
        "",
        "| Chapter | Section | Conjectures | Findings | Figures | Public Accessions | Directory |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for s in sections:
        sm = sec_meta[s["id"]]
        s_rows = [row_by_id[i["cid"]] for i in section_entries[s["id"]]]
        n_find = sum(1 for r in s_rows if r["status"] == "finding")
        n_fig = sum(r["num_figures"] for r in s_rows)
        n_acc = sum(r["num_data_accessions"] for r in s_rows)
        root_lines.append(
            f"| Chapter {sm['roman']} | **[{sm['title']}](./conjectures/{sm['slug']}/README.md)** | {len(s_rows)} | {n_find} | {n_fig} | {n_acc:,} | [`conjectures/{sm['slug']}/`](./conjectures/{sm['slug']}/) |"
        )

    root_lines.extend([
        "",
        "## Experimentally Supported Findings (4 / 270) / 已获实验验证的发现",
        "",
        "| ID | Chapter | Title | Card Summary |",
        "|---|---|---|---|",
    ])
    for r in findings_list:
        sm = sec_meta[r["section_id"]]
        root_lines.append(
            f"| [`#{r['id']}`](./{r['local_readme']}) | Ch. {sm['roman']}: {sm['title']} | **[{r['title_markdown']}](./{r['local_readme']})** | {r['card_short']} |"
        )

    root_lines.extend([
        "",
        "## Repository Layout / 仓库目录结构",
        "",
        "```text",
        "claude-conjectures/",
        "├── README.md                              # Master overview, chapter index & quick start",
        "├── ATTRIBUTION.md                         # Source attribution, citation & license notes",
        "├── conjectures/                           # All 270 conjectures organized into 8 chapters",
        "│   ├── 01-genetic-codes/                  # Chapter I (44 conjectures) + README.md",
        "│   │   ├── README.md                      # Chapter table with links & summaries",
        "│   │   └── c004/                          # Example conjecture folder (renders on GitHub)",
        "│   │       ├── README.md                  # Full prose, inline SVG/PNG figures, data, refs & BibTeX",
        "│   │       ├── page.json                  # Exact canonical JSON from conjectures.claude.com",
        "│   │       ├── figure.svg                 # Hero figure (SHA-256 verified)",
        "│   │       ├── share.png                  # Preview card image (SHA-256 verified)",
        "│   │       └── figures/                   # All evidence SVG/PNG figures (SHA-256 verified)",
        "│   ├── 02-gene-editors/                   # Chapter II (60 conjectures)",
        "│   ├── 03-splicing/                       # Chapter III (43 conjectures)",
        "│   ├── 04-central-dogma/                  # Chapter IV (3 conjectures)",
        "│   ├── 05-genome-rearrangement/           # Chapter V (33 conjectures)",
        "│   ├── 06-mobile-dna/                     # Chapter VI (33 conjectures)",
        "│   ├── 07-cellular-complexity/            # Chapter VII (33 conjectures)",
        "│   └── 08-animals-and-humans/             # Chapter VIII (21 conjectures)",
        "├── datasets/                              # Analysis-ready CSV, JSONL & Parquet tables",
        "│   ├── README.md                          # Complete schema dictionary & Python snippets",
        "│   ├── conjectures.{csv,jsonl,json,parquet}",
        "│   ├── blocks.{csv,jsonl,parquet}",
        "│   ├── data_sources.{csv,jsonl,parquet}",
        "│   ├── data_accessions.{csv,jsonl,parquet}",
        "│   ├── references.{csv,jsonl,parquet}",
        "│   ├── figures_manifest.{csv,jsonl,json,parquet}",
        "│   ├── topics_index.{csv,jsonl,parquet}",
        "│   └── related_graph.{csv,jsonl,parquet}",
        "├── docs/                                  # Verbatim site documentation pages",
        "│   ├── about.md                           # About Claude Conjectures",
        "│   ├── methods.md                         # Methods and tools overview",
        "│   ├── mgdb.md                            # mgdb (15B+ protein MCP database) docs & credits",
        "│   ├── via-align.md                       # VIA-align protein structure aligner docs",
        "│   ├── grants-faq.md                      # $100M Exploration Grants FAQ",
        "│   └── grant-terms.md                     # Exploration Grant Program Terms & Exhibit A",
        "├── paper/                                 # Official 53-page technical paper PDF",
        "│   └── scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf",
        "├── site/assets/                           # 19 official editorial illustrations (cover, chapters, motifs)",
        "├── raw/                                   # Raw site index.json, rss.xml & sitemap.xml",
        "└── scripts/                               # Reproducible archive sync & build scripts",
        "    ├── sync_from_site.py                  # Fetches & SHA-256 verifies all JSON + figures",
        "    └── build_archive.py                   # Generates all Markdown & CSV/JSONL/Parquet datasets",
        "```",
        "",
        "## Taxonomic & Topical Coverage / 物种与主题分布",
        "",
        "**Organisms:** " + " · ".join(f"{k} (`{v}`)" for k, v in org_counts.most_common()),
        "",
        "**Research Topics:** " + " · ".join(f"{k} (`{v}`)" for k, v in top_counts.most_common()),
        "",
        "**Data Modalities:** " + " · ".join(f"{k} (`{v}`)" for k, v in mod_counts.most_common()),
        "",
        "## Companion Official Resources / 官方配套资源",
        "",
        "- **Official Catalog Portal:** https://conjectures.claude.com",
        "- **Anthropic Announcement Blog:** https://www.anthropic.com/conjectures",
        "- **Technical Paper (PDF):** [Scaling agentic discovery reveals anomalous biological phenomena](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena) ([local copy](./paper/scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf))",
        "- **VIA-align (Apache 2.0):** https://github.com/anthropics/via-align ([local docs](./docs/via-align.md))",
        "- **mgdb MCP Connector (`https://mgdb.mcp.claude.com/mcp`):** https://conjectures.claude.com/methods/mgdb ([local docs](./docs/mgdb.md))",
        "",
        "## Attribution & Citation / 来源说明与引用",
        "",
        "All conjectures, scientific figures, site documentation, and the technical paper originate from **Anthropic's Claude Conjectures** (`conjectures.claude.com`). This repository is an independent, non-official structured archive and dataset repackaging created for open research, offline reading, programmatic analysis, and bioinformatics workflows. Please cite individual conjectures using the official BibTeX block at the bottom of each conjecture's `README.md`, and cite the technical paper:",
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
        "See [`ATTRIBUTION.md`](./ATTRIBUTION.md) and [`docs/mgdb.md`](./docs/mgdb.md) for upstream biological database credits (NCBI, ENA, JGI IMG, GTDB, UniProt, AlphaFold DB, PDB, ESM Atlas, BFVD, CATH, Pfam, Rfam, etc.).",
        "",
    ])
    (REPO_DIR / "README.md").write_text("\n".join(root_lines), encoding="utf-8")

    # Write ATTRIBUTION.md
    attribution_md = """# Attribution, Provenance, and Upstream Credits

## Primary Source

All conjecture texts, scientific figures, catalog metadata, documentation pages, editorial illustrations, and the technical report archived in this repository come from **Anthropic's Claude Conjectures**:

- **Portal:** https://conjectures.claude.com
- **Announcement:** https://www.anthropic.com/conjectures
- **Technical Paper:** Peter H. Yoon, Jonah Kallenbach, Tianyi Peng, Raul S. Molina, *et al.* (Anthropic, December 2026). *Scaling agentic discovery reveals anomalous biological phenomena*. https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena
- **Companion Open-Source Code:** VIA-align (Apache 2.0) — https://github.com/anthropics/via-align
- **Companion Database Service:** `mgdb` — https://conjectures.claude.com/methods/mgdb (results computed by Anthropic released under CC BY 4.0, or CC BY-SA 4.0 when derived in whole or part from GTDB, SPIRE, or CC BY-SA ESM Atlas data)

## Upstream Public Biological Databases

The sequence, proteomics, transcriptomics, and structural evidence referenced across the 270 conjectures come from public scientific repositories, each retaining its original license and attribution terms (see `datasets/data_sources.csv`, `datasets/data_accessions.csv`, and `docs/mgdb.md`):

- **NCBI** (BioProject, SRA, GenBank, RefSeq, GEO, Protein, PubMed/PMC)
- **EMBL-EBI** (ENA, PRIDE / ProteomeXchange, MGnify, Ensembl, InterPro/Pfam, AlphaFold DB)
- **DOE Joint Genome Institute (JGI)** (IMG, IMG/VR, GEM — produced by the US Department of Energy Joint Genome Institute, `https://ror.org/04xm1d337`, Contract No. DE-AC02-05CH11231, in collaboration with the user community)
- **RCSB PDB / wwPDB** (CC0), **AlphaFold DB** (DeepMind & EMBL-EBI, CC BY 4.0), **Meta ESM Atlas** / **Biohub ESM Atlas**, **BFVD**, **CATH**
- **UniProt** (UniRef100, UniParc, Swiss-Prot — CC BY 4.0)
- **GTDB** (release 232, CC BY-SA 4.0), **SPIRE** (CC BY-SA 4.0), **Logan**, **Rfam**, **RNAcentral**, **MassIVE**, **OpenNeuro**, **NGDC/CNCB**, **GTEx**, **Cellosaurus**, **Zenodo**

## Archive Scripts

The curation, verification, and dataset-packaging scripts under `scripts/` are provided for reproducible archiving and verification of the public catalog. This repository is an unofficial community/research archive and is not affiliated with or endorsed by Anthropic PBC.
"""
    (REPO_DIR / "ATTRIBUTION.md").write_text(attribution_md, encoding="utf-8")

    # Write .gitignore
    gitignore = """# Python
__pycache__/
*.py[cod]
.venv/
.pytest_cache/

# OS / Editor
.DS_Store
Thumbs.db
.vscode/
.idea/
"""
    (REPO_DIR / ".gitignore").write_text(gitignore, encoding="utf-8")

    print("=== BUILD SUMMARY ===")
    print(f"Conjectures built:     {len(conjecture_rows)}")
    print(f"  - Findings:          {len(findings_list)}")
    print(f"  - Being tested:      {len(being_tested_list)}")
    print(f"Blocks exported:       {len(block_rows)}")
    print(f"Data sources exported: {len(data_source_rows)}")
    print(f"Accessions exported:   {len(accession_rows)}")
    print(f"References exported:   {len(reference_rows)}")
    print(f"Figures verified:      {len(figure_rows)} ({total_fig_bytes/(1024*1024):.2f} MB)")
    print(f"Topic rows exported:   {len(topic_rows)}")
    print(f"Related edges:         {len(related_rows)}")


if __name__ == "__main__":
    main()
