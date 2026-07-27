from fastapi import APIRouter
from pydantic import BaseModel


from services.retrieval_service import search_similar_chunks
from services.context_service import build_context
from services.llm_service import generate_answer



router = APIRouter(
    prefix="/qa",
    tags=["Question Answering"]
)



class QuestionRequest(BaseModel):

    video_id: str
    question: str





@router.post("/ask")
def ask_question(
    request: QuestionRequest
):


    # Step 1: Retrieve relevant chunks from FAISS

    chunks = search_similar_chunks(
        request.video_id,
        request.question
    )



    # Step 2: Convert chunks into LLM context

    context = build_context(
        chunks
    )



    # Step 3: Generate final answer using LLM

    answer = generate_answer(
        request.question,
        context
    )



    # Step 4: Return clean response

    return {

        "video_id": request.video_id,

        "question": request.question,

        **answer

    }