import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import os
import uuid

chroma_client = chromadb.Client()
collection_store = {}

model = SentenceTransformer('all-MiniLM-L6-v2')

def ingest_pdf(pdf_path: str) -> str:
    unique_id = str(uuid.uuid4())
    collection = chroma_client.get_or_create_collection(name=unique_id)
    collection_store[str(unique_id)] = collection
    reader = PdfReader(pdf_path)
    text=""
    for page in reader.pages:
        text+=page.extract_text() + "\n"
        
    chunks = [part.strip() for part in text.split("\n") if part.strip()]
    
    ids=[f"chunk-{i}" for i in range(len(chunks))] #Generating id
    embeddings = model.encode(chunks).tolist()
    
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )
    
    return {"collection_id": unique_id, "chunks_ingested": len(chunks)}
    