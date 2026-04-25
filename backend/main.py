from fastapi import FastAPI, File, UploadFile
import shutil
from backend.models import ForecastRequest, AskRequest
from analytics.forecaster import run_forecast, summarize_forecast
from backend.rag_setup import ingest_pdf
from backend.query import query_policies
from backend.llm import generate_answer
app=FastAPI()

@app.get("/health")
def health():
    return {"status" : "ok"}

@app.post("/forecast")
def forecast(request: ForecastRequest):
    result = run_forecast(request.csv_path, request.periods)
    return {"forecast" : result}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    with open("temp.pdf", "wb") as f:
        shutil.copyfileobj(file.file, f)
    result = ingest_pdf("temp.pdf")
    return result

@app.post("/ask")
def ask(request: AskRequest):
    chunks = query_policies(request.question, request.collection_id)
    raw_forecast = run_forecast(request.csv_path)
    forecast_summary = summarize_forecast(raw_forecast)
    answer = generate_answer(request.question, chunks, forecast_summary)
    return {"answer": answer}

