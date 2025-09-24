# agents/career_researcher.py
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
from utils import llm, search_tool

def create_career_researcher_agent():
    prompt = hub.pull("hwchase17/react")  # Standard ReAct prompt
    agent = create_react_agent(llm, search_tool, prompt)
    executor = AgentExecutor(
        agent=agent,
        tools=search_tool,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=5
    )
    return executor

def research_career(role: str, location: str = "global") -> str:
    agent = create_career_researcher_agent()
    query = f"What are the current job market trends, average salary, and required skills for a {role} in {location}? Provide concise, actionable insights."
    response = agent.invoke({"input": query})
    return response["output"]