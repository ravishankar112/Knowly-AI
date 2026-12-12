<<<<<<< HEAD
# ✦ Knowly AI – Intelligent PDF RAG Chatbot

An AI-powered PDF Question Answering application built using **Retrieval-Augmented Generation (RAG)**. Knowly AI enables users to upload PDF documents and ask questions in natural language to receive relevant, context-aware answers powered by Large Language Models (LLMs).

## 🚀 Features

- 📄 **PDF Upload:** Upload and process PDF documents.
- ✂️ **Text Chunking:** Split documents into smaller, manageable text chunks.
- 🧠 **HuggingFace Embeddings:** Generate semantic embeddings using `all-MiniLM-L6-v2`.
- 🗄️ **Vector Database:** Store and manage document embeddings using ChromaDB.
- 🔍 **MMR Retrieval:** Retrieve relevant and diverse document chunks using Maximum Marginal Relevance.
- 🤖 **Groq LLM Integration:** Generate intelligent responses using Groq-powered LLMs.
- 💬 **Interactive Chatbot:** Ask questions and interact with PDF documents through Streamlit.
- 🔐 **Secure API Configuration:** Manage API keys using environment variables.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| Streamlit | Interactive Web Application |
| LangChain | RAG Application Framework |
| HuggingFace | Text Embeddings |
| all-MiniLM-L6-v2 | Embedding Model |
| ChromaDB | Vector Database |
| Groq | LLM Inference |
| PyPDF | PDF Document Processing |

## 🏗️ RAG Architecture

The application follows a Retrieval-Augmented Generation (RAG) pipeline:

1. **Document Upload:** User uploads a PDF document.
2. **Text Extraction:** PyPDFLoader extracts text from the PDF.
3. **Text Chunking:** RecursiveCharacterTextSplitter divides the extracted text into smaller chunks.
4. **Embedding Generation:** HuggingFace generates vector embeddings.
5. **Vector Storage:** ChromaDB stores the generated embeddings.
6. **Similarity Retrieval:** MMR Retriever searches for relevant document chunks.
7. **Context Processing:** Retrieved information is passed to the Groq LLM.
8. **Answer Generation:** The LLM generates a context-based response to the user's question.

## 📁 Project Structure

```text
Knowly-AI/
│
├── app.py
├── main.py
├── create_database.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── Document loaders/
├── assets/
└── chroma_db/
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ravishankar112/Knowly-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd Knowly-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project's root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the official Groq Console:

https://console.groq.com/keys

**Important:** Never upload your actual `.env` file or API keys to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the following URL in your browser:

```text
http://localhost:8501
```

## 🔄 How It Works

```text
       PDF Document
             |
             v
       PyPDFLoader
             |
             v
      Text Extraction
             |
             v
 Recursive Text Splitter
             |
             v
 HuggingFace Embeddings
             |
             v
         ChromaDB
             |
             v
       MMR Retriever
             |
             v
      Relevant Context
             |
             v
          Groq LLM
             |
             v
      AI-Generated Answer
```

## 🎯 Project Objective

The primary objective of Knowly AI is to simplify document understanding through AI-powered question answering. It allows users to interact with their PDF documents using natural language instead of manually searching through lengthy documents.

By combining semantic search, vector databases, and Large Language Models, Knowly AI provides an efficient way to retrieve relevant information from uploaded documents.

## 🔮 Future Enhancements

- Support for multiple PDF document uploads.
- Chat history and conversation management.
- Source-based answers with page references.
- Improved document retrieval and response accuracy.
- Support for additional document formats.

## 👨‍💻 Author

**Ravi Shankar Kumar**

- **GitHub:** https://github.com/ravishankar112
- **LinkedIn:** https://linkedin.com/in/ravi-shankar-kumar-618556297/

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, LangChain, ChromaDB, HuggingFace, Groq and Streamlit.**
=======
# Knowly-AI
AI-powered PDF Question Answering Chatbot using RAG, LangChain, HuggingFace, ChromaDB and Groq.
>>>>>>> 77670eb31e7c1c4e38a416ef7358ade5e1e0d364
