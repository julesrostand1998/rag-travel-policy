This project implements a Retrieval-Augmented Generation (RAG) pipeline that allows users to ask questions about a PDF document (e.g., travel insurance policy), retrieve the most relevant text passages using FAISS, and generate an answer using an LLM

1. Create and activate environment

conda create -n rag_env python=3.10
conda activate rag_env
   
2. Install dependencies

pip install -r requirements.txt

3. Place your PDF inside the data/ folder, then run:

python src/ingest_pdf.py

4. Build the FAISS index

python src/build_index.py

5. Run the API

uvicorn src.api:app --reload

6. Query through python

python src/query_rag.py


