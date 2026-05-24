import os

def get_file_path(filename):
    # Find the project root directory (parent of utils directory)
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Check under rag/documents
    file_path = os.path.join(project_root, "rag", "documents", filename)
    if not os.path.exists(file_path):
        # Fallback to absolute or current directory path
        if os.path.exists(filename):
            return filename
        raise FileNotFoundError(f"File path {file_path} does not exist")
        
    return file_path
