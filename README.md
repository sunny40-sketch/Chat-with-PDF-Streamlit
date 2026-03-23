# 📄 Chat with PDF — RAG Document Q&A App

Upload any PDF and ask questions about it in plain English. Get accurate, context-grounded answers instantly — powered by a RAG (Retrieval Augmented Generation) pipeline.

---

## 🚀 Live Demo
👉 [Click here to try it](https://your-streamlit-app-link.streamlit.app)

---

## 🔍 Problem
Reading long PDF documents is slow and painful. Critical information gets buried deep inside reports, contracts, and research papers.

## ✅ Solution
Chat with PDF lets you upload any document and ask a specific question — returning only the relevant content in seconds.

---

## ⚙️ How It Works

```
PDF Upload → Text Extraction (pypdf)
          → Chunking (500 chars, 50 overlap)
          → Embedding (HuggingFace sentence-transformers)
          → Vector Storage (ChromaDB)
          → Semantic Search (similarity search)
          → Answer returned to user
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| PDF Extraction | pypdf |
| Text Chunking | LangChain RecursiveCharacterTextSplitter |
| Embeddings | HuggingFace sentence-transformers (all-MiniLM-L6-v2) |
| Vector Storage | ChromaDB |
| Pipeline Coordination | LangChain |
| Frontend | Streamlit |

---

## 📦 Installation

```bash
git clone https://github.com/sunny40-sketch/Chat-with-PDF-Streamlit.git
cd Chat-with-PDF-Streamlit
pip install -r requirements.txt
streamlit run app.py
```

---

## 🧠 Key Design Decisions

- **Chunk size 500, overlap 50** — preserves context and meaning across chunk boundaries
- **all-MiniLM-L6-v2** — lightweight but accurate embedding model, fast for real-time use
- **Top-k=3 retrieval** — returns 3 most relevant chunks to build the answer context

---

## 📁 Project Structure

```
Chat-with-PDF-Streamlit/
├── app.py               # Main Streamlit application
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
```

---

## 👨‍💻 Author

**Sunny Kumar Kandula**
MS Artificial Intelligence — University of North Texas (2024)

🔗 [GitHub](https://github.com/sunny40-sketch) | [LinkedIn](https://linkedin.com/in/sunny-kumar-kandula-1a2095174)
