# agents/resume_builder.py
from langchain_core.prompts import ChatPromptTemplate
from utils import llm

def build_resume_section(target_role: str, experience: str, skills: str) -> str:
    prompt = ChatPromptTemplate.from_template(
        """
        You are a professional resume writer. Create a concise, ATS-friendly professional summary and skills section for a resume targeting the role: {target_role}.
        
        User's experience: {experience}
        User's skills: {skills}
        
        Output ONLY the resume section in plain text. Do not add explanations.
        """
    )
    chain = prompt | llm
    response = chain.invoke({
        "target_role": target_role,
        "experience": experience,
        "skills": skills
    })
    return response.content