# agents/interview_coach.py
from langchain_core.prompts import ChatPromptTemplate
from utils import llm

def generate_interview_prep(target_role: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """
        You are an expert interview coach. For the role of {target_role}, provide:
        1. 5 most common technical interview questions
        2. 3 behavioral questions (STAR format)
        3. One key tip to stand out
        
        Format the response clearly with bullet points. Keep it concise and actionable.
        """
    )
    chain = prompt | llm
    response = chain.invoke({"target_role": target_role})
    return response.content