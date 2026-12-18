#!/usr/bin/env python3
"""
Synchronize raw catalog index, per-conjecture canonical JSON pages,
SHA-256 verified figures, editorial artworks, and the technical paper
from https://conjectures.claude.com.
"""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import re
import time
import urllib.request
from pathlib import Path

BASE_URL = "https://conjectures.claude.com"
PAPER_URL = "https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena"
REPO_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_DIR / "raw"
CONJ_ROOT = REPO_DIR / "conjectures"
PAPER_DIR = REPO_DIR / "paper"


def fetch_bytes(url: str, retries: int = 4) -> bytes:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.read()
        except Exception as exc:
            if attempt == retries - 1:
                raise RuntimeError(f"Failed to fetch {url}: {exc}") from exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Unreachable fetch failure for {url}")


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PAPER_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Sync index.json, rss.xml, sitemap.xml
    for remote, local in [
        ("/data/index.json", RAW_DIR / "index.json"),
        ("/rss.xml", RAW_DIR / "rss.xml"),
        ("/sitemap.xml", RAW_DIR / "sitemap.xml"),
    ]:
        local.write_bytes(fetch_bytes(BASE_URL + remote))

    idx = json.loads((RAW_DIR / "index.json").read_text(encoding="utf-8"))
    col = idx["collections"][0]
    sections = sorted(col["body"]["sections"], key=lambda s: s["order"])
    sec_slug_map = {s["id"]: f"{s['order']:02d}-{s['id']}" for s in sections}

    conjs = idx["conjectures"]
    id_width = max(3, len(str(max(int(c["id"]) for c in conjs))))

    # 2. Sync page.json for every conjecture
    def sync_page(c: dict) -> tuple[Path, dict]:
        cid = str(c["id"])
        ver = c["current_version"]
        vinfo = next((v for v in c.get("versions", []) if v.get("version") == ver), c["versions"][-1])
        remote_path = vinfo.get("path") or f"c/{cid}/v{ver}/page.json"
        c_dir = CONJ_ROOT / sec_slug_map[c["section"]] / f"c{int(cid):0{id_width}d}"
        c_dir.mkdir(parents=True, exist_ok=True)
        dest = c_dir / "page.json"
        data = fetch_bytes(f"{BASE_URL}/data/{remote_path}")
        dest.write_bytes(data)
        return c_dir, json.loads(data.decode("utf-8"))

    file_jobs = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for c_dir, page in ex.map(sync_page, conjs):
            for f in page.get("files", []):
                m = re.search(r"/files/([0-9a-f]{64})-(\d+)/", f["path"])
                file_jobs.append((
                    f"{BASE_URL}/data/{f['path']}",
                    c_dir / f["name"],
                    m.group(1) if m else None,
                    int(m.group(2)) if m else None,
                ))

    # 3. Sync and SHA-256 verify all figures
    def sync_file(job: tuple[str, Path, str | None, int | None]) -> bool:
        url, dest, exp_sha, exp_len = job
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            cur = dest.read_bytes()
            if (exp_sha is None or hashlib.sha256(cur).hexdigest() == exp_sha) and (exp_len is None or len(cur) == exp_len):
                return False
        data = fetch_bytes(url)
        if exp_sha and hashlib.sha256(data).hexdigest() != exp_sha:
            raise ValueError(f"SHA-256 mismatch for {dest}")
        if exp_len is not None and len(data) != exp_len:
            raise ValueError(f"Size mismatch for {dest}")
        dest.write_bytes(data)
        return True

    downloaded = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for changed in ex.map(sync_file, file_jobs):
            if changed:
                downloaded += 1

    # 4. Sync technical paper PDF if missing
    pdf_dest = PAPER_DIR / "scaling-agentic-discovery-reveals-anomalous-biological-phenomena.pdf"
    if not pdf_dest.exists():
        pdf_dest.write_bytes(fetch_bytes(PAPER_URL))

    print(f"Synced {len(conjs)} conjectures and verified {len(file_jobs)} assets ({downloaded} newly downloaded).")


if __name__ == "__main__":
    main()
