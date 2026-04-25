from pydantic import BaseModel

class ForecastRequest(BaseModel):
    csv_path: str
    periods: int =30

class AskRequest(BaseModel):
    question:str
    collection_id: str
    csv_path: str