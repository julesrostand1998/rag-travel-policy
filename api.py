# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 22:42:28 2025

@author: user
"""

import os
import json
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from sentence_transformers import SentenceTransformer
import faiss
import openai
from prompts import RAG_PROMPT

DATA_DIR = Path(__file__).parent.parent / "data"
INDEX_PATH = DATA_DIR / "faiss_index.bin"
META_PATH = DATA_DIR / "meta.json"

openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()
sbert = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index(str(INDEX_PATH))
meta = json.loads(open(META_PATH, encoding="utf-8").read())

class Query(BaseModel):
    question: str
    k: int = 4

def retrieve(question, k=4):
    q_emb = sbert.encode([question], convert_to_numpy=True)
    faiss.normalize_L2(q_emb)
    D, I = index.search(q_emb, k)
    results = []
    for idx in I[0]:
        results.append(meta[idx])
    return results
'''
def call_llm(prompt):
    # Using the new 1.x API
    resp = openai.chat.completions.create(
        model="gpt-4o-mini",   # adjust according to your access
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0,
        max_tokens=400
    )
    # The new API returns a slightly different structure
    return resp.choices[0].message.content
'''

def call_llm(prompt):
    # Simulation d'une réponse LLM pour tests locaux
    return "Ceci est une réponse factice générée localement pour tester le RAG."


@app.post("/answer")
def answer(q: Query):
    retrieved = retrieve(q.question, k=q.k)
    retrieved_text = "\n\n".join([f"[{r['id']}] pages {r['meta']['pages']} : {r['meta']['snippet']} \n{r['text'][:400]}..." for r in retrieved])
    prompt = RAG_PROMPT.format(question=q.question, retrieved=retrieved_text)
    gen = call_llm(prompt)
    return {"answer": gen, "retrieved": retrieved}