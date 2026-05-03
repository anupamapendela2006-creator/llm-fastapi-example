from fastapi import FastAPI
from backend.models.models import sa_pipeline, query_index
from pydantic import BaseModel

class QARequest(BaseModel):
    question: str

class QAResponse(BaseModel):
    answer: str

class SentimentRequest(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    label: str
    score: float

app = FastAPI()

@app.post('/question-answering', response_model=QAResponse)
def query(query: QARequest):
    data = query.dict()
    return {'answer': query_index(data['question'])}

@app.post('/sentiment-analysis', response_model=SentimentResponse)
def query(query: SentimentRequest):
    data = query.dict()
    return sa_pipeline(data['text'])[0]
@app.post("/sentiment", response_model=SentimentResponse)
def get_sentiment(request: SentimentRequest):
    # This uses the sa_pipeline you imported on Line 2
    result = sa_pipeline(request.text)[0]
    return {"label": result["label"], "score": result["score"]}