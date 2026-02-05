from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings


def create_chroma_db(docs, persist_dir="chroma_db"):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

    db = Chroma.from_documents(
        docs,
        embedding=embeddings,
        persist_directory=persist_dir
    )

    db.persist()
    return db


def load_chroma_db(persist_dir="chroma_db"):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

    db = Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings
    )

    return db
