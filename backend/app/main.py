from fastapi import FastAPI
from pydantic import BaseModel
from .pii_masker import mask_pii
from .llm_client import get_llm_response

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    strategy: str = "redact"  # redact | hash | fpe

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.post("/chat")
def chat(req: ChatRequest):
    masked = mask_pii(req.message, req.strategy)
    llm_output = get_llm_response(masked)
    return {
        "masked_input": masked,
        "llm_output": llm_output
    }
# Temporary print to ensure the file is loading
print("DEBUG: main.py file loaded successfully!")


