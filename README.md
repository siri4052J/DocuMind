<div align="center">

# DocuMind

### AI Document Intelligence & RAG Studio

**Beyond reading. Start understanding.**

Transform complex documents into intelligent conversations,
actionable insights and source-grounded answers.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge)
![FAISS](https://img.shields.io/badge/FAISS-6366F1?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-34D399?style=for-the-badge)

</div>

---

## Overview

DocuMind is an AI-powered document intelligence platform built
using Retrieval-Augmented Generation (RAG).

It combines local vector embeddings, semantic retrieval and
large language models to enable natural-language interaction
with PDF documents, supported by page-level source references.

The application is designed around modular engineering,
transparent retrieval and measurable inference performance.

## Application Showcase

### Intelligence Workspace

![Dashboard](screenshots/dashboard.png)

### AI Document Assistant

![Document Assistant](screenshots/document-assistant.png)

### Semantic Search

![Semantic Search](screenshots/semantic-search.png)

### Source Evidence

![Source Evidence](screenshots/source-evidence.png)

## Core Features

| Feature | Description |
|---|---|
| Document Intelligence | Extract and process text-based PDF documents |
| RAG Pipeline | Retrieve relevant context before generating answers |
| Local Embeddings | Generate semantic vectors locally |
| Vector Search | FAISS-powered similarity retrieval |
| Source Citations | Trace retrieved evidence to PDF pages |
| AI Assistant | Natural-language document question answering |
| Performance Analytics | Monitor generation latency and token usage |
| Persistent History | Restore document-specific conversations |
| JSON Export | Export conversation records |
| Signature UI | Custom dark-mode intelligence workspace |

## System Architecture

```mermaid
flowchart TD
    A[PDF Document] --> B[PyMuPDF Text Extraction]
    B --> C[Document Chunking]
    C --> D[Sentence Transformer Embeddings]
    D --> E[FAISS Vector Index]

    F[User Question] --> G[Query Embedding]
    G --> H[Semantic Retrieval]
    E --> H

    H --> I[Context Construction]
    F --> I
    I --> J[Groq LLM]
    J --> K[Answer and Source Citations]

    K --> L[Streamlit Interface]
    K --> M[SQLite History]
    M --> N[JSON Export]
```

## Technology Stack

| Layer | Technology |
|---|---|
| Application | Python |
| Interface | Streamlit |
| LLM Inference | Groq API |
| Embeddings | Sentence Transformers |
| Vector Index | FAISS |
| Document Processing | PyMuPDF |
| Persistence | SQLite |
| Testing | Unittest |
| Version Control | Git and GitHub |

## Observed Performance

The following results were observed during an initial local
test using a three-page academic document.

| Metric | Observed Result |
|---|---:|
| Document pages | 3 |
| Extracted words | 870 |
| Generated chunks | 10 |
| Retrieved chunks | 5 |
| Generation latency | 1.0 seconds |
| Reported token usage | 1,267 |

These results represent a single observed execution, not a
comprehensive benchmark. Performance varies with document
size, query complexity, model selection and network conditions.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/siri4052J/DocuMind.git
cd DocuMind
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Add your Groq API credentials to the environment file.

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never commit actual API credentials.

### 5. Launch the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

The embedding model may require an initial download.

## Project Structure

```text
DocuMind/
├── app.py
├── config.py
├── rag_engine.py
├── document_processor.py
├── embeddings.py
├── vector_store.py
├── database.py
├── requirements.txt
├── .env.example
├── .gitignore
├── .streamlit/
├── tests/
├── screenshots/
├── sample.pdf
├── PROJECT_CONTEXT.md
├── VALIDATION.md
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Automated Testing

```bash
python -m unittest discover -s tests -v
```

The test suite covers document chunking, overlap validation,
conversation persistence and citation handling.

See [VALIDATION.md](VALIDATION.md) for validation details.

## Privacy and Security

- API credentials are excluded from version control.
- Embeddings are generated locally.
- Retrieved document excerpts and questions are sent to Groq.
- Conversation history and retrieved excerpts are stored locally.
- Confidential documents should not be uploaded without
  appropriate authorization and privacy safeguards.

## Current Limitations

- Initial release supports text-based PDFs.
- Scanned documents require future OCR integration.
- Semantic similarity scores are not accuracy percentages.
- Source identifiers do not guarantee factual correctness.
- Generated answers should be verified against source documents.
- API availability depends on provider limits.
- This is a local application, not an enterprise-hardened service.

## Future Roadmap

- [ ] Multi-document intelligence
- [ ] OCR and scanned PDF support
- [ ] Hybrid semantic and keyword retrieval
- [ ] Advanced reranking
- [ ] Retrieval accuracy evaluation
- [ ] Document comparison
- [ ] Multi-user authentication
- [ ] Cloud deployment
- [ ] Enterprise knowledge management
- [ ] Production observability

## License

Distributed under the MIT License.
See [LICENSE](LICENSE) for details.

## Author

**Shreyansh**

[GitHub Profile](https://github.com/siri4052J)

---

<div align="center">

**DocuMind — Understand more. Search less.**

Built with Python, RAG and Generative AI.

</div>
