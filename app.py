import streamlit as st
import os
from dotenv import load_dotenv
from utils.load_docs import load_documents
from utils.vectorstore_utils import create_vectorstore
from utils.qa_engine import get_answer
from config import MAX_FILES

load_dotenv()

st.set_page_config(page_title="📚 RAG Document QA Assistant", layout="wide")
st.title("📚 RAG Document QA Assistant")
st.caption("Upload your documents and ask anything — powered by RAG pipeline.")

# Sidebar for LLM selection and API keys
st.sidebar.header("⚙️ Settings")
llm_choice = st.sidebar.selectbox("Select LLM:", ["HuggingFace (Free)", "Gemini", "OpenAI"])

gemini_key = st.sidebar.text_input("Gemini API Key (optional)", type="password")
openai_key = st.sidebar.text_input("OpenAI API Key (optional)", type="password")

uploaded_files = st.file_uploader("📂 Upload your documents", accept_multiple_files=True, type=["pdf", "txt", "docx"])

if uploaded_files:
    if len(uploaded_files) > MAX_FILES:
        st.warning(f"You can upload up to {MAX_FILES} files only.")
    else:
        with st.spinner("Processing documents..."):
            docs = load_documents(uploaded_files)
            vectorstore = create_vectorstore(docs)

        query = st.text_input("💬 Ask a question about your documents:")

        if query:
            with st.spinner("Finding the best answer..."):
                answer, top_chunks = get_answer(query, vectorstore, llm_choice, gemini_key, openai_key)

            st.success(answer)

            with st.expander("📑 Top 3 Retrieved Chunks"):
                for i, chunk in enumerate(top_chunks, start=1):
                    st.markdown(f"**Chunk {i}:** {chunk[:500]}...")

st.markdown("---")
st.markdown("Made with ❤️ by **Bhavesh Korane**")
