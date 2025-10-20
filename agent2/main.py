import os
from datetime import date
from dotenv import load_dotenv
from google.genai import types
from google.adk.agents import Agent
from google.adk.tools import FunctionTool, google_search

# Load environment variables from .env
load_dotenv()

today = date.today()

# -------------------------------
# Pattern Learning Tools
# -------------------------------
def demonstrate_sub_agents(query: str) -> str:
    """
    Demonstrate sub-agent patterns with specialized agents.
    """
    return f"Sub-agent demonstration for: {query}\n\nThis shows how to delegate tasks to specialized agents like data collectors, analyzers, and report generators."

def demonstrate_sequences(query: str) -> str:
    """
    Demonstrate sequential processing patterns.
    """
    return f"Sequence demonstration for: {query}\n\nThis shows step-by-step workflows: Input → Clean → Transform → Analyze → Output"

def demonstrate_loops(query: str) -> str:
    """
    Demonstrate loop processing patterns.
    """
    return f"Loop demonstration for: {query}\n\nThis shows iterative processing for batch operations and conditional loops."

def demonstrate_parallel(query: str) -> str:
    """
    Demonstrate parallel processing patterns.
    """
    return f"Parallel demonstration for: {query}\n\nThis shows concurrent execution across multiple agents for faster processing."

def demonstrate_combined(query: str) -> str:
    """
    Demonstrate combined workflow patterns.
    """
    return f"Combined workflow demonstration for: {query}\n\nThis shows complex workflows combining sub-agents, sequences, loops, and parallel processing."

# Create tools
sub_agent_tool = FunctionTool(func=demonstrate_sub_agents)
sequence_tool = FunctionTool(func=demonstrate_sequences)
loop_tool = FunctionTool(func=demonstrate_loops)
parallel_tool = FunctionTool(func=demonstrate_parallel)
combined_tool = FunctionTool(func=demonstrate_combined)

# -------------------------------
# Define the root agent for ADK
# -------------------------------
root_agent = Agent(
    model=os.getenv("SEARCH_AGENT_MODEL", "gemini-2.5-flash"),
    name="adk_patterns_agent",  # ADK expects this variable for CLI/Web
    instruction="""
    You are an ADK patterns learning agent. You can demonstrate different ADK patterns:
    
    1. Sub-agents: Agent delegation and specialization
    2. Sequences: Step-by-step workflows  
    3. Loops: Iterative processing
    4. Parallel: Concurrent execution
    5. Combined: Complex workflows
    
    Use the appropriate tool based on what the user wants to learn about.
    """,
    global_instruction=f"Today's date: {today}. You are a comprehensive ADK patterns learning agent.",
    tools=[sub_agent_tool, sequence_tool, loop_tool, parallel_tool, combined_tool, google_search],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)