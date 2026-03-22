from langchain_community.document_loaders import PyMuPDFLoader
import os

def load_pdfs(data_folder):
    documents = []
    for file in os.listdir(data_folder):
        if file.endswith(".pdf"):
            file_path = os.path.join(data_folder,file)
            loader = PyMuPDFLoader(file_path)
            docs = loader.load()
            documents.extend(docs)

    return documents