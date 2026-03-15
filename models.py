from pydantic import BaseModel

class KeywordRequest(BaseModel):
    keyword: str

class IntentResponse(BaseModel):
    keyword: str
    intent: str
    reason: str
