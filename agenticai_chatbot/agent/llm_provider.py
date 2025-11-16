from langchain_groq import ChatGroq
# from langchain_openai import ChatOpenAI

from langchain_google_genai import GoogleGenerativeAI

from app.config import GROQ_API_KEY,GEMINI_API_KEY


def get_llm(provider,model):
    if provider =="Groq":
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY NOT FOUND")
        return ChatGroq(model=model, api_key=GROQ_API_KEY)
    elif provider =="Gemini":
        if not GEMINI_API_KEY:
            raise ValueError("NOT FOUND")
        return GoogleGenerativeAI(model=model,api_key=GEMINI_API_KEY)
    else:
        raise ValueError("unknown provider:{provider}")
    
        

