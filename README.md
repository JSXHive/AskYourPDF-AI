# 📄 AskYourPDF AI (RAG Pipeline)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini%201.5%20Flash-orange?logo=google&logoColor=white)
![Gradio](https://img.shields.io/badge/UI-Gradio-FF7C00?logo=gradio&logoColor=white)
![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-green)
![LangChain](https://img.shields.io/badge/Framework-LangChain-blueviolet)

A smart **Retrieval-Augmented Generation (RAG)** system that allows users to upload PDF documents and ask questions. The system retrieves relevant context from the document and generates accurate, evidence-based answers using **Google's Gemini 2.5 Flash**.

---

## 🚀 Features

* **🔍 Advanced PDF Processing:** accurately extracts text using `pypdf` and splits it into manageable chunks using LangChain's `RecursiveCharacterTextSplitter`.
* **🧠 Semantic Search:** Utilizes **Google's text-embedding-004** to create high-quality vector embeddings.
* **⚡ Fast Retrieval:** Stores and retrieves vector embeddings using **ChromaDB** for low-latency context fetching.
* **🤖 Hallucination-Free AI:** Powered by **Gemini 2.5 Flash**, ensuring answers are strictly based on the provided document context.
* **🎨 Interactive UI:** Features a clean, user-friendly interface built with **Streamlit**, supporting drag-and-drop uploads and chat history.


---

## 🛠️ Tech Stack

| Component | Technology Used |
| :--- | :--- |
| **LLM** | Google Gemini 2.5 Flash |
| **Embeddings** | Google text-embedding-004 |
| **Vector Database** | ChromaDB (In-memory) |
| **Orchestration** | LangChain |
| **User Interface** | Streamlit |
| **Language** | Python |

---

## 🧠 Architecture (RAG Pipeline)

The system follows a standard RAG workflow to ensure accuracy and context awareness:

```mermaid
graph TD
    A[User Uploads PDF] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Vector Embeddings]
    D --> E[(ChromaDB)]
    F[User Asks Question] --> E
    E --> G[Relevant Chunks]
    G --> H[Gemini Flash LLM]
    H --> I[Final Answer]
```
---


## 📸 Screenshot of Application

### User Interface


![App Interface](assets\Img1.jpeg)
![App Interface](assets\img2.jpeg)




