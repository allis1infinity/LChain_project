from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

print("GOOGLE_API_KEY set:", bool(os.getenv("GEMINI_API_KEY")))

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.5
)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="""Explain the following topic for a beginner: {topic}. Please ensure the output is well-structured, uses paragraphs, and includes bullet points 
    for better readability, so that the text does not appear as a single long line.
    """
)

chain = prompt | llm

result = chain.invoke({"topic": "LangChain та LangGraph"})

print(result)
