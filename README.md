# 📚 RAG Document QA Assistant

A fully modular Retrieval-Augmented Generation (RAG) web application built with **Python**, **Streamlit**, and **LangChain**.  
Allows users to upload multiple documents and query them using AI models like HuggingFace, Gemini, and OpenAI.

## 🚀 Features
- Upload up to N documents (configurable in `.env`)
- Supports `.pdf`, `.docx`, `.txt`
- Select LLM backend: HuggingFace (Free), Gemini, or OpenAI
- View top 3 retrieved chunks + final answer
- Persistent FAISS vector store

## 🛠️ Setup
```bash
git clone <your_repo_url>
cd rag_app
pip install -r requirements.txt
```
Create a `.env` file with your keys:
```bash
HUGGINGFACE_API_KEY=
GEMINI_API_KEY=
OPENAI_API_KEY=
MAX_FILES=5
```

## 🧠 Run Locally
```bash
streamlit run app.py
```

## 🌐 Deploy on Streamlit Cloud
1. Push to GitHub
2. Go to https://share.streamlit.io
3. Select repo and `app.py`
4. Add secrets in "Settings → Secrets"

---
**Made with ❤️ by Bhavesh Korane**
