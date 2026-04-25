import streamlit as st
import requests

API_URL = "http://127.0.0.1:8001"

st.title("Supply Chain AI Assistant")

# --- PDF Upload Section ---
st.subheader("Step 1: Upload Policy Document")
uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    if "collection_id" not in st.session_state:
        with st.spinner("Processing document..."):
            response = requests.post(
                f"{API_URL}/upload",
                files={"file": (uploaded_file.name, uploaded_file, "application/pdf")}
            )
            if response.status_code == 200:
                data = response.json()
                st.session_state.collection_id = data["collection_id"]
                st.success(f"Document ingested. {data['chunks_ingested']} chunks processed.")
            else:
                st.error("Failed to upload document.")

# --- Chat Section ---
if "collection_id" in st.session_state:
    st.subheader("Step 2: Ask a Question")
    question = st.text_input("Enter your question", placeholder="Should I reorder Dove Shampoo?")
    csv_path = st.text_input("CSV path for forecast", value="data/sample_sales.csv")

    if st.button("Ask"):
        if question.strip() == "":
            st.warning("Please enter a question.")
        else:
            with st.spinner("Thinking..."):
                response = requests.post(
                    f"{API_URL}/ask",
                    json={
                        "question": question,
                        "collection_id": st.session_state.collection_id,
                        "csv_path": csv_path
                    }
                )
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer returned.")
                    st.subheader("Answer")
                    st.write(answer)
                else:
                    st.error("Failed to get an answer.")
