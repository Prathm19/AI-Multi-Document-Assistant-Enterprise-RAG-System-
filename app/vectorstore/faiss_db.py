from langchain_community.vectorstores import FAISS
from app.config import VECTOR_DB_PATH


def create_vector_db(chunks, embedder):
    db = FAISS.from_documents(chunks, embedder)
    db.save_local(VECTOR_DB_PATH)
    return db


def load_vector_db(embedder):
    return FAISS.load_local(
        VECTOR_DB_PATH,
        embedder,
        allow_dangerous_deserialization=True
    )