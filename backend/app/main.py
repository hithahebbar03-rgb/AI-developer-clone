from fastapi import FastAPI
from pydantic import BaseModel
from app.services.gemini_service import ask_gemini

app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "AI Developer Clone is running 🚀"}

@app.post("/chat")
def chat(request: ChatRequest):
    reply = ask_gemini(request.prompt)
    return {
        "response": reply
    }