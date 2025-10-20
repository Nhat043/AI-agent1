# agents/main/agent.py
"""
Main ADK patterns learning agent for the web interface.
"""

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
    return f"""Sub-agent demonstration for: {query}

This shows how to delegate tasks to specialized agents:

🔹 **Data Collector Agent**: Gathers information from various sources
🔹 **Data Analyzer Agent**: Analyzes data for insights and patterns  
🔹 **Report Generator Agent**: Creates comprehensive reports

**Example Workflow:**
1. Research Coordinator receives query
2. Delegates data collection to Data Collector
3. Delegates analysis to Data Analyzer  
4. Delegates report generation to Report Generator
5. Returns final comprehensive report

**Benefits:**
- Modularity and reusability
- Clear separation of concerns
- Easy to maintain and extend"""

def demonstrate_sequences(query: str) -> str:
    """
    Demonstrate sequential processing patterns.
    """
    return f"""Sequence demonstration for: {query}

This shows step-by-step workflows where each step depends on the previous one:

🔹 **Step 1: Input** - Data ingestion and validation
🔹 **Step 2: Cleaning** - Remove duplicates, fix formatting
🔹 **Step 3: Transformation** - Convert to required format
🔹 **Step 4: Analysis** - Extract insights and patterns
🔹 **Step 5: Output** - Generate final results

**Example Pipeline:**
Raw Data → Clean Data → Transformed Data → Analysis → Report

**Benefits:**
- Clear workflow progression
- Easy error handling
- Dependency management"""

def demonstrate_loops(query: str) -> str:
    """
    Demonstrate loop processing patterns.
    """
    return f"""Loop demonstration for: {query}

This shows iterative processing for batch operations:

🔹 **Batch Processing**: Process multiple items in batches
🔹 **Conditional Loops**: Continue until condition is met
🔹 **Iterative Improvement**: Refine results through iterations

**Example Use Cases:**
- Process 1000 documents in batches of 50
- Improve data quality through multiple iterations
- Continue processing until target quality is reached

**Benefits:**
- Efficient resource utilization
- Scalable processing
- Quality control through iterations"""

def demonstrate_parallel(query: str) -> str:
    """
    Demonstrate parallel processing patterns.
    """
    return f"""Parallel demonstration for: {query}

This shows concurrent execution across multiple agents:

🔹 **News Agent**: Searches news articles
🔹 **Academic Agent**: Searches research papers
🔹 **Social Agent**: Searches social media
🔹 **Technical Agent**: Searches documentation

**Example Workflow:**
All agents run simultaneously → Combine results → Comprehensive report

**Benefits:**
- Faster execution (3-5x speedup)
- Better resource utilization
- Comprehensive coverage"""

def demonstrate_combined(query: str) -> str:
    """
    Demonstrate combined workflow patterns.
    """
    return f"""Combined workflow demonstration for: {query}

This shows complex workflows combining all patterns:

🔹 **Phase 1: Parallel Research** - Multiple agents research simultaneously
🔹 **Phase 2: Sequential Analysis** - Step-by-step data processing
🔹 **Phase 3: Iterative Improvement** - Refine results through loops
🔹 **Phase 4: Final Validation** - Quality assurance and reporting

**Example Complex Workflow:**
Research (Parallel) → Analysis (Sequence) → Improvement (Loops) → Validation (Sub-agents)

**Benefits:**
- Maximum flexibility
- Optimal performance
- Real-world applicability"""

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
    name="adk_patterns_agent",
    instruction="""
    You are an ADK patterns learning agent. You can demonstrate different ADK patterns:
    
    1. Sub-agents: Agent delegation and specialization
    2. Sequences: Step-by-step workflows  
    3. Loops: Iterative processing
    4. Parallel: Concurrent execution
    5. Combined: Complex workflows
    
    Use the appropriate tool based on what the user wants to learn about.
    Provide detailed explanations with examples and benefits.
    """,
    global_instruction=f"Today's date: {today}. You are a comprehensive ADK patterns learning agent.",
    tools=[sub_agent_tool, sequence_tool, loop_tool, parallel_tool, combined_tool, google_search],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)
