import streamlit as st
from pypdf import PdfReader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

st.set_page_config(page_title="Chat with PDF", page_icon="📄")
st.title("📄 Chat with PDF")
st.write("Upload any PDF and ask questions about it. Get instant answers powered by RAG.")

def load_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_text(text)

def create_vectorstore(chunks):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    docs = [Document(page_content=chunk) for chunk in chunks]
    vectorstore = Chroma.from_documents(documents=docs, embedding=embeddings)
    return vectorstore

def search_pdf(vectorstore, query, k=3):
    results = vectorstore.similarity_search(query, k=k)
    context = "\n\n".join([doc.page_content for doc in results])
    return context

# File upload
pdf_file = st.file_uploader("Upload your PDF", type=["pdf"])

# Question input
question = st.text_input("Ask a question about your PDF", placeholder="e.g. What is this document about?")

if st.button("Get Answer"):
    if pdf_file is None:
        st.warning("Please upload a PDF first.")
    elif not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Reading PDF and searching for answer..."):
            try:
                text = load_pdf(pdf_file)
                if not text.strip():
                    st.error("Could not extract text from this PDF. Please try another file.")
                else:
                    chunks = chunk_text(text)
                    vectorstore = create_vectorstore(chunks)
                    context = search_pdf(vectorstore, question)

                    st.subheader("Answer")
                    st.success(context)

                    with st.expander("View full prompt"):
                        prompt = f"""Answer the question based on the context below.
If the answer is not in the context, say "I couldn't find that in the document."

Context:
{context}

Question: {question}

Answer:"""
                        st.code(prompt)

            except Exception as e:
                st.error(f"Error: {str(e)}")
