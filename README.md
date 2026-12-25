# Uni Help Desk

A RAG based university help desk chatbot that answers questions only from university policy documents.

## Documents Used
- LibraryRules.pdf
- HostelRules.pdf
- Fee and payment policy.pdf
- Faculty Guideline staff only.pdf
- Examination Policy.pdf
- Attendence policy.pdf

## Tech Stack
- Python, Streamlit
- FAISS for vector search
- Sentence Transformers for embeddings
- Groq LLM for answer generation

## Project Structure
- app.py - Streamlit interface
- rag.py - FAISS search
- llm.py - Groq answer generation
- config.py - Project settings
- faiss_index/ - Vector database created in Google Colab

## How It Works
1. PDFs were loaded and split into chunks in Google Colab
2. Embeddings were created and saved in a FAISS index
3. User asks a question in Streamlit
4. Relevant chunks are retrieved from FAISS
5. Groq generates an answer only from those chunks

Users can only ask questions. They cannot upload or change documents.
