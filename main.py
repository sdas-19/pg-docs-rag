from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class QuestionRequest(BaseModel):
        question: str


@app.get("/")
def health_check():
    return {"status": "ok", "project": "pg-docs-rag"}


@app.post("/ask")
def ask_question(payload: QuestionRequest):
    return {
        "question": payload.question,
        "answer": "Abhi Postgres connect nahi hua hai — yeh test response hai!",
        "citations": [],
    }
