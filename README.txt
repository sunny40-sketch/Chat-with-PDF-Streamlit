# Chat with PDF — RAG Application

## What it does
Upload any PDF and ask questions about it.
The app finds relevant sections and answers accurately.

## Pipeline
1. Extract text from PDF using pypdf
2. Split into chunks (size=500, overlap=50)
3. Convert chunks to embeddings using HuggingFace all-MiniLM-L6-v2
4. Store in ChromaDB vector database
5. Search similar chunks for user query
6. Build prompt with retrieved context
7. Send to LLM for final answer (requires API key)

## Tech Stack
Python, LangChain, ChromaDB, HuggingFace, pypdf, Gradio

## How to Run
pip install langchain langchain-community chromadb 
pip install sentence-transformers pypdf gradio
jupyter notebook chat_with_pdf.ipynb