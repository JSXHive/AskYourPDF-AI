from langchain.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI

def create_rag_chain(vector_db):
    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        temperature=0.3
    )

    retriever = vector_db.as_retriever(search_kwargs={"k": 4})

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )

    return qa_chain
