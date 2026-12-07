from langchain_google_genai import ChatGoogleGenerativeAI

import os

from dotenv import load_dotenv
load_dotenv()

class LLMService:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL"),
             google_api_key=os.getenv("GOOGLE_API_KEY")        )
    
    def get_structured_llm(self, schema):
        return self.llm.with_structured_output(schema)