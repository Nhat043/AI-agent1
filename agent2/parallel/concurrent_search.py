# parallel/concurrent_search.py
"""
Parallel Example: Concurrent Processing with Multiple Agents

This demonstrates how to run multiple agents in parallel
for faster processing and better resource utilization.
"""

import os
import asyncio
import time
from typing import List, Dict, Any
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import FunctionTool, google_search
from google.genai import types

load_dotenv()

# -------------------------------
# Specialized Search Agents
# -------------------------------
def search_news(query: str) -> str:
    """
    Search for news articles.
    """
    return f"News search results for: {query}"

def search_academic(query: str) -> str:
    """
    Search for academic papers.
    """
    return f"Academic search results for: {query}"

def search_social(query: str) -> str:
    """
    Search social media content.
    """
    return f"Social media results for: {query}"

def search_technical(query: str) -> str:
    """
    Search technical documentation.
    """
    return f"Technical documentation results for: {query}"

# Create tools
news_tool = FunctionTool(func=search_news)
academic_tool = FunctionTool(func=search_academic)
social_tool = FunctionTool(func=search_social)
technical_tool = FunctionTool(func=search_technical)

# Create specialized agents
news_agent = Agent(
    model="gemini-2.5-flash",
    name="news_agent",
    instruction="You are a news search specialist. Find current news articles and recent developments.",
    tools=[google_search, news_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

academic_agent = Agent(
    model="gemini-2.5-flash", 
    name="academic_agent",
    instruction="You are an academic research specialist. Find scholarly articles and research papers.",
    tools=[google_search, academic_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

social_agent = Agent(
    model="gemini-2.5-flash",
    name="social_agent", 
    instruction="You are a social media specialist. Find social media content and public opinions.",
    tools=[google_search, social_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.3)
)

technical_agent = Agent(
    model="gemini-2.5-flash",
    name="technical_agent",
    instruction="You are a technical documentation specialist. Find technical guides and documentation.",
    tools=[google_search, technical_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Parallel Processing Orchestrator
# -------------------------------
class ParallelSearchEngine:
    """
    Orchestrates parallel searches across multiple agents.
    """
    
    def __init__(self):
        self.agents = {
            "news": news_agent,
            "academic": academic_agent,
            "social": social_agent,
            "technical": technical_agent
        }
        self.results = {}
    
    async def search_parallel(self, query: str, agent_types: List[str] = None) -> Dict[str, Any]:
        """
        Run parallel searches across multiple agents.
        """
        if agent_types is None:
            agent_types = list(self.agents.keys())
        
        print(f"🔄 Parallel Search: {query}")
        print(f"Using agents: {', '.join(agent_types)}")
        print("=" * 50)
        
        start_time = time.time()
        
        # Create tasks for parallel execution
        tasks = []
        for agent_type in agent_types:
            if agent_type in self.agents:
                task = self._run_agent_search(agent_type, query)
                tasks.append(task)
        
        # Run all tasks in parallel
        print("🚀 Starting parallel execution...")
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Process results
        self.results = {}
        for i, agent_type in enumerate(agent_types):
            if i < len(results):
                if isinstance(results[i], Exception):
                    self.results[agent_type] = f"Error: {str(results[i])}"
                else:
                    self.results[agent_type] = results[i]
        
        print(f"⏱️  Parallel execution completed in {execution_time:.2f} seconds")
        
        return {
            "query": query,
            "results": self.results,
            "execution_time": execution_time,
            "agents_used": agent_types
        }
    
    async def _run_agent_search(self, agent_type: str, query: str) -> str:
        """
        Run a single agent search.
        """
        agent = self.agents[agent_type]
        print(f"🔍 {agent_type.upper()} agent starting...")
        
        try:
            async for response in agent.run_live(f"Search for: {query}"):
                if hasattr(response, 'text'):
                    result = response.text
                    print(f"✅ {agent_type.upper()} agent completed")
                    return result
        except Exception as e:
            print(f"❌ {agent_type.upper()} agent error: {e}")
            raise e
    
    def get_combined_results(self) -> str:
        """
        Combine all search results into a comprehensive report.
        """
        if not self.results:
            return "No results available"
        
        combined = "=== COMBINED SEARCH RESULTS ===\n\n"
        
        for agent_type, result in self.results.items():
            combined += f"--- {agent_type.upper()} SEARCH ---\n"
            combined += f"{result}\n\n"
        
        return combined

# -------------------------------
# Sequential vs Parallel Comparison
# -------------------------------
class SearchComparison:
    """
    Compare sequential vs parallel execution.
    """
    
    def __init__(self):
        self.parallel_engine = ParallelSearchEngine()
    
    async def run_sequential_search(self, query: str, agent_types: List[str]) -> Dict[str, Any]:
        """
        Run searches sequentially (one after another).
        """
        print(f"🔄 Sequential Search: {query}")
        print("=" * 50)
        
        start_time = time.time()
        results = {}
        
        for agent_type in agent_types:
            if agent_type in self.parallel_engine.agents:
                print(f"🔍 Running {agent_type} agent...")
                agent = self.parallel_engine.agents[agent_type]
                
                async for response in agent.run_live(f"Search for: {query}"):
                    if hasattr(response, 'text'):
                        results[agent_type] = response.text
                        print(f"✅ {agent_type} completed")
                        break
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        return {
            "query": query,
            "results": results,
            "execution_time": execution_time,
            "method": "sequential"
        }
    
    async def run_parallel_search(self, query: str, agent_types: List[str]) -> Dict[str, Any]:
        """
        Run searches in parallel.
        """
        return await self.parallel_engine.search_parallel(query, agent_types)
    
    async def compare_methods(self, query: str, agent_types: List[str]) -> Dict[str, Any]:
        """
        Compare sequential vs parallel execution.
        """
        print("🏁 PERFORMANCE COMPARISON")
        print("=" * 60)
        
        # Run sequential
        print("\n1️⃣ SEQUENTIAL EXECUTION")
        sequential_result = await self.run_sequential_search(query, agent_types)
        
        # Run parallel
        print("\n2️⃣ PARALLEL EXECUTION")
        parallel_result = await self.run_parallel_search(query, agent_types)
        
        # Calculate speedup
        speedup = sequential_result["execution_time"] / parallel_result["execution_time"]
        
        print(f"\n📊 COMPARISON RESULTS:")
        print(f"Sequential Time: {sequential_result['execution_time']:.2f}s")
        print(f"Parallel Time: {parallel_result['execution_time']:.2f}s")
        print(f"Speedup: {speedup:.2f}x faster")
        
        return {
            "sequential": sequential_result,
            "parallel": parallel_result,
            "speedup": speedup
        }

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("=== Parallel Processing Examples ===")
    print("This demonstrates concurrent execution with multiple agents.")
    
    # Example query
    query = "artificial intelligence trends 2024"
    agent_types = ["news", "academic", "social", "technical"]
    
    async def run_examples():
        # Example 1: Parallel Search
        print("\n1️⃣ PARALLEL SEARCH")
        print("=" * 40)
        
        parallel_engine = ParallelSearchEngine()
        parallel_results = await parallel_engine.search_parallel(query, agent_types)
        
        print(f"\n📊 PARALLEL RESULTS:")
        for agent_type, result in parallel_results["results"].items():
            print(f"{agent_type.upper()}: {result[:100]}...")
        
        print(f"\n⏱️  Execution Time: {parallel_results['execution_time']:.2f} seconds")
        
        # Example 2: Performance Comparison
        print("\n2️⃣ SEQUENTIAL vs PARALLEL COMPARISON")
        print("=" * 50)
        
        comparison = SearchComparison()
        comparison_results = await comparison.compare_methods(query, agent_types)
        
        print(f"\n🎯 FINAL COMPARISON:")
        print(f"Sequential: {comparison_results['sequential']['execution_time']:.2f}s")
        print(f"Parallel: {comparison_results['parallel']['execution_time']:.2f}s")
        print(f"Speedup: {comparison_results['speedup']:.2f}x faster")
        
        # Example 3: Combined Results
        print("\n3️⃣ COMBINED RESULTS")
        print("=" * 40)
        
        combined = parallel_engine.get_combined_results()
        print(combined)
    
    asyncio.run(run_examples())
