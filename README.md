# SupplyBot — Supply Chain AI Assistant

A supply chain decision-support platform that combines **RAG (Retrieval-Augmented Generation)** with **time-series demand forecasting** to help supply chain managers make smarter reorder decisions.

---

## What It Does

A manager uploads a policy document (PDF) and asks questions like:

> "Should I reorder this product?"

The system answers by combining:
- **Policy context** — retrieved from the uploaded PDF using semantic search
- **Demand forecast** — generated from historical sales data using Prophet
- **LLM generation** — a local language model synthesizes both into a plain-English answer

---

## Architecture

```
Manager
  ├── Uploads PDF → FastAPI /upload → ChromaDB (vector store)
  ├── Uploads CSV → FastAPI (forecast data)
  └── Asks question → FastAPI /ask
                          ├── RAG: ChromaDB semantic search → policy chunks
                          ├── Forecast: Prophet → demand summary
                          └── LLM: flan-t5-small → final answer
                                        ↓
                               Streamlit Chat UI
```

---

## Tech Stack

| Component | Technology |
|---|---|
| API Framework | FastAPI |
| Vector Database | ChromaDB |
| Embeddings | SentenceTransformers (all-MiniLM-L6-v2) |
| Forecasting | Prophet (Meta) |
| LLM | flan-t5-small (HuggingFace, local) |
| UI | Streamlit |
| PDF Processing | PyPDF |
| Data | Pandas, NumPy |

---

## Project Structure

```
SupplyBot/
├── app.py                  # Streamlit UI
├── backend/
│   ├── main.py             # FastAPI endpoints
│   ├── models.py           # Pydantic request models
│   ├── rag_setup.py        # PDF ingestion + ChromaDB
│   ├── query.py            # Semantic search
│   └── llm.py              # Local LLM generation
├── analytics/
│   └── forecaster.py       # Prophet forecasting
├── scripts/
│   ├── generate_data.py    # Synthetic sales data generator
│   └── ingest.py           # One-shot PDF ingestion script
└── data/
    ├── policies.pdf         # Sample policy document
    └── sample_sales.csv     # Sample sales data
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/upload` | Upload and ingest a PDF |
| POST | `/ask` | Ask a question (RAG + forecast + LLM) |
| POST | `/forecast` | Get raw demand forecast |

---

## Setup

### 1. Install dependencies

```bash
pip install fastapi uvicorn chromadb sentence-transformers pypdf prophet pandas numpy transformers torch streamlit requests python-multipart
```

### 2. Generate sample data

```bash
python scripts/generate_data.py
```

### 3. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload --port 8001
```

### 4. Start the Streamlit UI

```bash
streamlit run app.py
```

### 5. Use the app

- Open `http://localhost:8501` in your browser
- Upload a policy PDF
- Type your question
- Get an AI-generated reorder recommendation

---

## How It Works

### RAG Pipeline
1. PDF is uploaded and split into text chunks
2. Each chunk is converted to a vector embedding using SentenceTransformers
3. Embeddings are stored in ChromaDB with a unique collection ID per upload
4. When a question is asked, it is embedded and ChromaDB returns the top 3 most semantically similar chunks

### Forecasting Pipeline
1. Historical sales CSV is read by Prophet
2. Prophet fits a trend + seasonality model
3. Forecast is summarized into trend direction, average demand, and demand range

### Generation
1. Policy chunks + forecast summary + question are combined into a prompt
2. flan-t5-small generates a plain-English answer locally (no API key needed)

---

## Notes

- The LLM runs fully locally — no OpenAI API key required
- Each PDF upload creates an isolated ChromaDB collection
- CSV must have a date column and a numeric value column named `ds` and `y` (Prophet format)
- Answer quality depends on the size of the LLM — upgrade to `flan-t5-base` or larger for better responses

---

## Author

[Mahdeen](https://github.com/Mahdeen52) — built as a first AI/ML project to learn RAG, vector databases, time-series forecasting, and LLM integration from scratch.
