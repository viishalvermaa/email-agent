import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def get_model():
    # This configures the OpenAI client to talk to gemini free tier
    return ChatOpenAI(
        model="gemini-2.5-flash-lite",
        openai_api_key=os.getenv("GOOGLE_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )
