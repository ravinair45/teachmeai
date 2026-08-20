from fastapi import APIRouter

from backend.models.schemas import ChatRequest, ChatResponse
from backend.services.rag import ask_question

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    result = ask_question(
        question=request.question,
        class_name=request.class_name,
        subject=request.subject,
    )

    return ChatResponse(
        answer=result["answer"],
        sources=result["sources"],
    )