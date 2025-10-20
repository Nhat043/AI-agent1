# sub_agents/research_agent.py
"""
Sub-Agent Example: Research Agent with Specialized Sub-agents

This demonstrates how to create specialized sub-agents that handle
different aspects of research tasks.
"""

import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import FunctionTool, google_search
from google.genai import types

load_dotenv()

# -------------------------------
# Sub-Agent 1: Data Collector
# -------------------------------
def collect_data(query: str) -> str:
    """
    Collect raw data from various sources.
    """
    return f"Collected data for: {query}"

data_collector_tool = FunctionTool(func=collect_data)

data_collector_agent = Agent(
    model="gemini-2.5-flash",
    name="data_collector",
    instruction="You are a data collection specialist. Gather comprehensive information from multiple sources.",
    tools=[google_search, data_collector_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Sub-Agent 2: Data Analyzer
# -------------------------------
def analyze_data(data: str) -> str:
    """
    Analyze collected data for patterns and insights.
    """
    return f"Analysis of: {data} - Found key insights and patterns."

analyzer_tool = FunctionTool(func=analyze_data)

data_analyzer_agent = Agent(
    model="gemini-2.5-flash",
    name="data_analyzer", 
    instruction="You are a data analysis expert. Extract insights, patterns, and key findings from data.",
    tools=[analyzer_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# -------------------------------
# Sub-Agent 3: Report Generator
# -------------------------------
def generate_report(analysis: str) -> str:
    """
    Generate a comprehensive report from analysis.
    """
    return f"Report generated based on: {analysis}"

report_tool = FunctionTool(func=generate_report)

report_generator_agent = Agent(
    model="gemini-2.5-flash",
    name="report_generator",
    instruction="You are a report writing specialist. Create clear, comprehensive reports from analysis.",
    tools=[report_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.3)
)

# -------------------------------
# Main Research Agent (Orchestrator)
# -------------------------------
def delegate_to_sub_agent(sub_agent_name: str, task: str) -> str:
    """
    Delegate tasks to appropriate sub-agents.
    """
    if sub_agent_name == "data_collector":
        return f"Delegating data collection task: {task}"
    elif sub_agent_name == "data_analyzer":
        return f"Delegating analysis task: {task}"
    elif sub_agent_name == "report_generator":
        return f"Delegating report generation task: {task}"
    else:
        return f"Unknown sub-agent: {sub_agent_name}"

delegation_tool = FunctionTool(func=delegate_to_sub_agent)

main_research_agent = Agent(
    model="gemini-2.5-flash",
    name="main_research_agent",
    instruction="""
    You are a research coordinator. You have access to specialized sub-agents:
    
    1. data_collector - Gathers information from various sources
    2. data_analyzer - Analyzes data for insights and patterns  
    3. report_generator - Creates comprehensive reports
    
    Workflow:
    1. First, delegate data collection to data_collector
    2. Then, delegate analysis to data_analyzer
    3. Finally, delegate report generation to report_generator
    
    Always coordinate between sub-agents to ensure smooth workflow.
    """,
    tools=[delegation_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("=== Sub-Agent Research System ===")
    print("Available sub-agents:")
    print("1. data_collector - Data collection specialist")
    print("2. data_analyzer - Data analysis expert") 
    print("3. report_generator - Report writing specialist")
    print("4. main_research_agent - Research coordinator")
    print("\nType 'exit' to quit")
    
    while True:
        user_query = input("\nEnter research topic: ")
        if user_query.lower() in ["exit", "quit"]:
            break
            
        print(f"\nResearching: {user_query}")
        print("=" * 50)
        
        # Simulate the research workflow
        import asyncio
        
        async def run_research():
            async for response in main_research_agent.run_live(user_query):
                if hasattr(response, 'text'):
                    print(f"Main Agent: {response.text}")
                    break
        
        asyncio.run(run_research())
