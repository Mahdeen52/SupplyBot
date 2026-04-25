from backend.rag_setup import ingest_pdf

result = ingest_pdf("data/policies.pdf")
print(result)