import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.rag_setup import model, collection_store


def query_policies( question: str, collection_id: str, n_results:int=3)-> list:
    collection = collection_store[collection_id]
    question_embedding = model.encode(question).tolist() #embedding the question
    results = collection.query(
        query_embeddings =[question_embedding],
        n_results=n_results
    ) #Searching the database for the most relevant chunks

    return results["documents"][0]
    