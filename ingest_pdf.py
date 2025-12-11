# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 22:13:12 2025

@author: user
"""

from pathlib import Path
import pdfplumber
import re
import json

DATA_DIR = Path(__file__).parent.parent / "data"
PDF_PATH = DATA_DIR / "travel_policy.pdf"
OUT_CHUNKS = DATA_DIR / "chunks.json"

def pdf_to_text(pdf_path):
    texts = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            texts.append({"page": i+1, "text": text})
    return texts

def split_into_chunks(paragraphs, max_chars=1000):
    chunks = []
    cur = ""
    cur_pages = []
    for p in paragraphs:
        t = p["text"].strip()
        if not t:
            continue
        # split long pages into paragraphs by blank lines
        parts = re.split(r'\n\s*\n', t)
        for part in parts:
            if not part.strip():
                continue
            if len(cur) + len(part) + 1 <= max_chars:
                cur += ("\n\n" + part) if cur else part
                cur_pages.append(p["page"])
            else:
                if cur:
                    chunks.append({"text": cur.strip(), "pages": list(set(cur_pages))})
                cur = part
                cur_pages = [p["page"]]
    if cur:
        chunks.append({"text": cur.strip(), "pages": list(set(cur_pages))})
    return chunks

def build_metadata(chunks):
    out = []
    for i, c in enumerate(chunks):
        snippet = c["text"][:160].replace("\n"," ")
        meta = {
            "id": f"chunk_{i}",
            "text": c["text"],
            "meta": {
                "snippet": snippet,
                "pages": c["pages"],
                "source": PDF_PATH.name,
                "chunk_index": i
            }
        }
        out.append(meta)
    return out

def main():
    pages = pdf_to_text(PDF_PATH)
    chunks = split_into_chunks(pages, max_chars=1000)
    data = build_metadata(chunks)
    OUT_CHUNKS.parent.mkdir(parents=True, exist_ok=True)
    OUT_CHUNKS.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(data)} chunks to {OUT_CHUNKS}")

if __name__ == "__main__":
    main()