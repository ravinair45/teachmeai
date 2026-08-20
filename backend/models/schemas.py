from pydantic import BaseModel


class Source(BaseModel):
    book: str
    page: int

class ChatRequest(BaseModel):
    class_name: str
    subject: str
    question: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]