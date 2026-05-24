from langchain_text_splitters import RecursiveCharacterTextSplitter

def ingest_chunks(docs):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = text_splitter.split_text(docs)
    return chunks
    