# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 22:41:57 2025

@author: user
"""

import json
from pathlib import Path
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

DATA_DIR = Path(__file__).parent.parent / "data"
CHUNKS_JSON = DATA_DIR / "chunks.json"
INDEX_PATH = DATA_DIR / "faiss_index.bin"
META_PATH = DATA_DIR / "meta.json"

def main():
    chunks = json.loads(open(CHUNKS_JSON, encoding="utf-8").read())
    texts = [c["text"] for c in chunks]
    model = SentenceTransformer("all-MiniLM-L6-v2")   # rapide et efficace
    embeddings = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
    # normalize for cosine with IndexFlatIP
    faiss.normalize_L2(embeddings)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    faiss.write_index(index, str(INDEX_PATH))
    open(META_PATH, "w", encoding="utf-8").write(json.dumps(chunks, ensure_ascii=False, indent=2))
    print("Index saved:", INDEX_PATH)

if __name__ == "__main__":
    main()