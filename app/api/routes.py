from fastapi import APIRouter
from app.embeddings.embedder import get_embedder
from app.vectorstore.faiss_db import load_vector_db
from app.rag.retriever import retrieve_docs
from app.rag.generator import generate_answer

router = APIRouter()

@router.post("/ask")
def ask_question(question: str):

    embedder = get_embedder()
    db = load_vector_db(embedder)

    docs = retrieve_docs(db, question)
    context = " ".join([d.page_content for d in docs])

    answer = generate_answer(context, question)

    return {"answer": answer.replace("\\n", "\n")}

    # return {"answer": answer}