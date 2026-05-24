# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Environment Setup

```bash
python -m venv .venv
source .venv/bin/activate          # macOS/Linux
pip install -r requirements.txt
```

## Running the System

The platform has three components that must run together:

**1. LLM inference server** (llama.cpp, OpenAI-compatible on port 8080):
```bash
llama-server -hf ggml-org/gemma-3-1b-it-GGUF
```

**2. API gateway** (FastAPI on port 9000, proxies to port 8080):
```bash
cd api-gateway
uvicorn app:app --host 0.0.0.0 --port 9000
```

**3. RAG pipeline** (run from project root):
```bash
python -m rag.orchestrator
```

## Architecture

```
User → api-gateway/app.py (port 9000)
         └→ llama-server (port 8080, OpenAI-compatible)

RAG pipeline (offline / on-demand):
  rag/documents/*.pdf
    → rag/retrieve.py  (PyPDFLoader)
    → rag/ingest.py    (RecursiveCharacterTextSplitter: 1000 chars, 150 overlap)
    → rag/embed.py     (sentence-transformers, writes to ChromaDB)
    → rag/retrieve.py  (semantic search against ChromaDB)
    → LLM via llama-server
```

Key design decisions:
- The API gateway (`api-gateway/app.py`) is a thin proxy — it forwards raw payloads to the llama.cpp OpenAI-compatible endpoint. RAG context injection must happen before this layer.
- `utils/files.py:get_file_path()` resolves document paths relative to `rag/documents/`. Always place source PDFs there.
- `rag/orchestrator.py` is the entry point for the RAG pipeline; `rag/embed.py` is currently a stub awaiting ChromaDB integration.
- The venv uses Python 3.14; run all commands with the venv activated.
