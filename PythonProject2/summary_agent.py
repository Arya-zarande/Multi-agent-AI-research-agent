from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def summarize(text):

    prompt = f"""
    You are an expert research assistant.

    Summarize the following research and provide:

    1. Overview
    2. Key Points
    3. Benefits
    4. Challenges
    5. Conclusion

    Research:

    {text}
    """

    response = llm.invoke(prompt)

    return response.content