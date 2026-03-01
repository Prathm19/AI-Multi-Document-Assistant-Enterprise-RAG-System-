# from langchain.embeddings import HuggingFaceEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import MODEL_NAME

def get_embedder():
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)