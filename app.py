from dotenv import load_dotenv
load_dotenv()


import streamlit as st
import os
from pdf_loader import load_pdf
from chroma_store import create_chroma_db, load_chroma_db
from rag_pipeline import create_rag_chain

st.set_page_config(page_title="AI PDF Chatbot", page_icon="🤖", layout="wide")

st.markdown("""
<style>
.chat-box {
    background-color:#f0f2f6;
    padding:15px;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

st.title("📚 RAG Based AI PDF Chatbot")
st.write("Upload a PDF and ask intelligent questions")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    file_path = f"data/uploads/{uploaded_file.name}"

    os.makedirs("data/uploads", exist_ok=True)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("PDF uploaded successfully!")

    if st.button("Process PDF"):
        with st.spinner("Reading & indexing PDF..."):

            pages = load_pdf(file_path)
            db = create_chroma_db(pages)

            st.success("PDF processed and stored in vector DB!")

st.divider()

question = st.text_input("Ask a question from the PDF:")

if question:
    db = load_chroma_db()
    rag_chain = create_rag_chain(db)

    with st.spinner("Thinking..."):
        result = rag_chain(question)

    st.markdown("### 🤖 Answer")
    st.markdown(f"<div class='chat-box'>{result['result']}</div>", unsafe_allow_html=True)
