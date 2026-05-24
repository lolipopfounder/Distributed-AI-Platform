import os
from rag.retrieve import load_pdf

if __name__ == "__main__":
    documents = load_pdf("Distributed Local Ai Platform Rag Build Guide.pdf")
    print(f"Loaded {len(documents)} documents.")
    print(f"Type of document: {type(documents)}")
    print(documents)