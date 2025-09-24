# agents/skill_gap_analyzer.py
from langchain_core.prompts import ChatPromptTemplate
from utils import llm

def analyze_skill_gap(target_role: str, current_skills: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """
        You are a career coach. The user wants to become a {target_role}.
        Their current skills are: {current_skills}.
        
        Analyze the skill gap and recommend:
        1. Top 3 missing hard skills
        2. Top 2 missing soft skills
        3. Free or low-cost learning resources (e.g., Coursera, YouTube, freeCodeCamp)
        
        Keep it practical and encouraging.
        """
    )
    chain = prompt | llm
    response = chain.invoke({
        "target_role": target_role,
        "current_skills": current_skills
    })
    return response.content