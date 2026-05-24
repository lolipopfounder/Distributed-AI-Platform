import os
from langchain_community.document_loaders import PyPDFLoader
from utils.files import get_file_path

def load_pdf(file_path):
    file_path = get_file_path(file_path)
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents
