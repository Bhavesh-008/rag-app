from langchain.llms import HuggingFacePipeline
from langchain.chat_models import ChatOpenAI
import google.generativeai as genai
from transformers import pipeline

def load_llm(choice, gemini_key=None, openai_key=None):
    if choice.startswith("HuggingFace"):
        pipe = pipeline("text-generation", model="mistralai/Mistral-7B-Instruct-v0.2")
        return HuggingFacePipeline(pipeline=pipe)

    elif choice == "Gemini" and gemini_key:
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel("gemini-pro")
        return model

    elif choice == "OpenAI" and openai_key:
        return ChatOpenAI(openai_api_key=openai_key, model_name="gpt-3.5-turbo")

    else:
        raise ValueError("Invalid LLM choice or missing API key")
