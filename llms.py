from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

def analyst_llm():
    return ChatOpenAI(model="gpt-4o", temperature=0)

def researcher_llm():
    return ChatAnthropic(model="claude-3-5-sonnet-20241022", temperature=0)

def engineer_llm():
    return ChatGroq(model="llama-3.1-70b-versatile", temperature=0)

def critic_llm():
    return ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)

def chairman_llm(streaming=False):
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-pro",
        temperature=0,
        streaming=streaming
    )
