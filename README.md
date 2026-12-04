# DocuMind — AI Document Intelligence & RAG Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-UI-red) ![License](https://img.shields.io/badge/License-MIT-green)

A local-first PDF question-answering prototype using semantic retrieval and Groq inference. Embeddings and indexing run locally; retrieved excerpts and questions are sent to Groq. Do not upload confidential documents. Local SQLite history retains excerpts.

## Features
- Text-based PDF extraction, overlapping page-aware chunks, local normalized embeddings and FAISS cosine retrieval.
- Document chat, semantic search, inspectable evidence, citation-ID validation, generation latency and token usage.
- Persistent document-specific history, JSON export and history clearing.

## Architecture
```mermaid
flowchart TD
 A[PDF] --> B[PyMuPDF extraction]
 B --> C[Page-aware chunks]
 C --> D[Sentence Transformers]
 D --> E[FAISS index]
 Q[Question] --> R[Semantic retrieval]
 E --> R
 R --> G[Groq generation]
 G --> H[Answer and evidence]
 H --> I[SQLite history]
```

## Setup (macOS)
Use Python 3.11 or 3.12 recommended. From the project directory:
```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
nano .env
python -m streamlit run app.py
```
Set your own Groq key. First indexing downloads the public embedding model. Model availability and free-tier quotas may change. No paid service is required if free quotas suffice.

## Tests
```bash
python -m unittest discover -s tests -v
```
The core tests use a mock LLM. Live API, embedding and platform integration must be verified separately. See VALIDATION.md.

## Limitations
Text PDFs only, one active PDF at a time, 30 MB/500 pages maximum. Tables and complex layouts may extract imperfectly. Citation validation checks identifiers, not factual entailment. Similarity is not confidence. Broad summaries may omit material because retrieval uses only selected chunks. No authentication, OCR or production security guarantees. Generation latency excludes indexing and retrieval. Previous questions are used as a simple retrieval heuristic. No measured benchmark claims yet.

## License
MIT.
