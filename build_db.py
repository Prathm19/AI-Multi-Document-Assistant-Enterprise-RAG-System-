from app.ingestion.document_loader import load_pdf
from app.ingestion.chunking import split_documents
from app.embeddings.embedder import get_embedder
from app.vectorstore.faiss_db import create_vector_db
import os

# Folder where PDFs are stored
DATA_PATH = "data/raw_docs"


def build_vector_database():
    all_docs = []

    # Load all PDFs inside folder
    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            file_path = os.path.join(DATA_PATH, file)
            print(f"Loading: {file}")

            docs = load_pdf(file_path)
            all_docs.extend(docs)

    print("Splitting documents into chunks...")
    chunks = split_documents(all_docs)

    print("Creating embeddings...")
    embedder = get_embedder()

    print("Building FAISS vector database...")
    create_vector_db(chunks, embedder)

    print("✅ Vector DB created successfully!")


if __name__ == "__main__":
    build_vector_database()