# Distributed AI Platform

Building a Distributed Local AI + RAG Platformwith llama.cpp, LangChain, and ChromaDB

- A distributed on-prem AI inference system using llama.cpp across heterogeneous hardware
- A Retrieval-Augmented Generation (RAG) stack using LangChain + ChromaDBA privacy-focused internal knowledge assistant for company documents
- Near-zero inference cost compared to external API usage

The goal is not just to run a local model, but to build a system architecture that can:
- Serve multiple users
- Run across different machines and hardware types
- Handle sensitive internal documents
- Scale incrementally
- Deliver low-latency semantic search and Q&A


## To get started:
1. Clone the repo and navigate to the project directory
2. Activate the virtual environment and install dependencies

set up a virtual environment:
```bash
python -m venv .venv
```

activate the virtual environment:
macOS/Linux:
```bash
source .venv/bin/activate
```
Windows:
```bash
.venv\Scripts\activate
```

3. Install the required Python packages
```bash
pip install -r requirements.txt
```

4. Start the distributed inference server
```bash
# Launch OpenAI-compatible API server
llama-server -hf ggml-org/gemma-3-1b-it-GGUF
```

5. Run the RAG application
```bash
python rag_app.py
```

6. Start the web interface
```bash
cd api-gateway
uvicorn app:app --host 0.0.0.0 --port 9000
```
7. Access the web interface at `http://localhost:9000` and start asking questions!

