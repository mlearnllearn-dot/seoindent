from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from openai_intent import analyze_intent_openai
from models import KeywordRequest, IntentResponse
import json

app = FastAPI(title="AI Search Intent Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze", response_model=IntentResponse)
def analyze(request: KeywordRequest):
    ai_response = analyze_intent_openai(request.keyword)
    data = json.loads(ai_response)

    return {
        "keyword": request.keyword,
        "intent": data["intent"],
        "reason": data["reason"]
    }
