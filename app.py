
import os
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

st.set_page_config(
    page_title="Knowly AI",
    page_icon="✦",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg,#08111f,#101d32,#102c3b);
    color: white;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.hero {
    padding: 35px;
    border-radius: 22px;
    background: linear-gradient(120deg,#173c55,#164d55);
    border: 1px solid #32647a;
    margin-bottom: 25px;
}

.hero h1 {
    font-family: 'Space Grotesk';
    font-size: 42px;
    color: white;
}

.hero p {
    color: #c2dce5;
    font-size: 16px;
}

.stButton button {
    background: #12a89d;
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background: #17c5b5;
    color: white;
}

[data-testid="stChatMessage"] {
    background: #172a40;
    border: 1px solid #29465f;
    border-radius: 15px;
}

[data-testid="stFileUploader"] {
    background: #14283b;
    border-radius: 15px;
    padding: 12px;
}

h2, h3 {
    color: #e4f5fa;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>✦ Knowly AI</h1>
    <p>Your Intelligent PDF Assistant</p>
    <p>Upload documents and get instant AI-powered answers.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "doc_name" not in st.session_state:
    st.session_state.doc_name = None


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("✦ Knowly AI")

    st.markdown("### Upload your PDF")

    uploaded_file = st.file_uploader(
        "Choose PDF file",
        type=["pdf"]
    )

    if st.button("Create Knowledge Base"):

        if uploaded_file:

            with st.spinner("Processing your document..."):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    pdf_path = temp_file.name

                try:
                    # Load PDF
                    loader = PyPDFLoader(pdf_path)
                    docs = loader.load()

                    # Split text
                    splitter = RecursiveCharacterTextSplitter(
                        chunk_size=1000,
                        chunk_overlap=200
                    )

                    chunks = splitter.split_documents(docs)

                    # Create embeddings
                    embedding_model = HuggingFaceEmbeddings(
                        model_name="sentence-transformers/all-MiniLM-L6-v2"
                    )

                    # Store in Chroma
                    st.session_state.vectorstore = Chroma.from_documents(
                        documents=chunks,
                        embedding=embedding_model,
                        persist_directory="chroma_db"
                    )

                    st.session_state.doc_name = uploaded_file.name
                    st.session_state.messages = []

                    st.success("Knowledge Base Created!")

                    st.info(f"Total chunks: {len(chunks)}")

                finally:
                    os.remove(pdf_path)

        else:
            st.warning("Please upload a PDF first.")

    st.markdown("---")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# ---------------- MAIN CHAT ----------------

col1, col2 = st.columns([2, 1])

with col1:

    st.subheader("💬 Chat with your PDF")

    if st.session_state.doc_name:
        st.caption(f"Active document: {st.session_state.doc_name}")

    else:
        st.info("Upload a PDF to start chatting.")

    # Show chat history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    query = st.chat_input("Ask anything about your document...")

    if query:

        st.session_state.messages.append({
            "role": "user",
            "content": query
        })

        with st.chat_message("user"):
            st.markdown(query)

        if st.session_state.vectorstore is None:

            answer = "Please upload a PDF and create the knowledge base first."

        elif not os.getenv("GROQ_API_KEY"):

            answer = "GROQ_API_KEY is missing. Please add it to your .env file."

        else:

            with st.spinner("AI is thinking..."):

                # MMR Retriever
                retriever = st.session_state.vectorstore.as_retriever(
                    search_type="mmr",
                    search_kwargs={
                        "k": 4,
                        "fetch_k": 10,
                        "lambda_mult": 0.5
                    }
                )

                # Retrieve documents
                docs = retriever.invoke(query)

                context = "\n\n".join(
                    doc.page_content for doc in docs
                )

                # Prompt
                prompt = ChatPromptTemplate.from_messages([
                    (
                        "system",
                        """
                        You are a helpful AI assistant.

                        Use ONLY the provided context to answer.

                        If the answer is not present in context,
                        say:
                        I could not find the answer in the document.
                        """
                    ),
                    (
                        "human",
                        """
                        Context:
                        {context}

                        Question:
                        {question}
                        """
                    )
                ])

                # LLM
                llm = ChatGroq(
                    model="openai/gpt-oss-120b",
                    temperature=0
                )

                final_prompt = prompt.invoke({
                    "context": context,
                    "question": query
                })

                response = llm.invoke(final_prompt)

                answer = response.content

        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# ---------------- RIGHT PANEL ----------------

with col2:

    st.subheader("📚 Workspace")

    st.markdown("### Document Status")

    if st.session_state.doc_name:
        st.success("Document Ready")
        st.write(st.session_state.doc_name)
    else:
        st.warning("No document uploaded")

    st.markdown("---")

    st.subheader("⚡ How it works")

    st.markdown("""
    **01** Upload PDF

    **02** Split into chunks

    **03** Generate embeddings

    **04** Store in Chroma DB

    **05** Retrieve using MMR

    **06** Generate AI answer
    """)

    st.markdown("---")

    st.caption("Powered by LangChain + HuggingFace + Chroma + Groq")
