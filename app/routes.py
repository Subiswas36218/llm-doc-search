from fastapi import APIRouter, HTTPException, UploadFile, File
from app.rag_pipeline import generate_answer
from app.utils import extract_text_from_pdf, prepare_documents, allowed_file
from app.vector_store import ingest_documents
from app.embeddings import get_embedding

router = APIRouter()


@router.get("/")
def home():
    return {"message": "LLM Document Search API"}


@router.post("/query/")
def query(q: str):
    if not q or not q.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    answer = generate_answer(q)
    return {"answer": answer}


@router.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload and process document (PDF/TXT/DOCX)
    """

    # ✅ Validate file
    if not allowed_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT, DOCX files are allowed"
        )

    # 📄 Extract text
    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(file.file)
    else:
        text = (await file.read()).decode("utf-8")

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Could not extract text"
        )

    # ✂️ Chunking
    chunks = prepare_documents([text])

    # 🧠 Store in FAISS
    ingest_documents(chunks, get_embedding)

    return {
        "message": "File uploaded and processed successfully",
        "chunks_added": len(chunks)
    }