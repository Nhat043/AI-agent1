# combined/complex_workflow.py
"""
Combined Example: Complex Workflow with Sub-agents, Sequences, Loops, and Parallel Processing

This demonstrates how to combine all patterns into a sophisticated workflow.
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
# Sub-Agents for Different Tasks
# -------------------------------
def research_topic(topic: str) -> str:
    """Research a specific topic."""
    return f"Research completed for: {topic}"

def analyze_data(data: str) -> str:
    """Analyze research data."""
    return f"Analysis completed for: {data}"

def generate_report(analysis: str) -> str:
    """Generate a report from analysis."""
    return f"Report generated: {analysis}"

def validate_content(content: str) -> str:
    """Validate content quality."""
    return f"Validation completed for: {content}"

# Create tools
research_tool = FunctionTool(func=research_topic)
analysis_tool = FunctionTool(func=analyze_data)
report_tool = FunctionTool(func=generate_report)
validation_tool = FunctionTool(func=validate_content)

# Research Agent
research_agent = Agent(
    model="gemini-2.5-flash",
    name="research_agent",
    instruction="You are a research specialist. Gather comprehensive information on given topics.",
    tools=[google_search, research_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# Analysis Agent
analysis_agent = Agent(
    model="gemini-2.5-flash",
    name="analysis_agent",
    instruction="You are a data analyst. Extract insights and patterns from research data.",
    tools=[analysis_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.3)
)

# Report Agent
report_agent = Agent(
    model="gemini-2.5-flash",
    name="report_agent",
    instruction="You are a report writer. Create comprehensive reports from analysis.",
    tools=[report_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# Validation Agent
validation_agent = Agent(
    model="gemini-2.5-flash",
    name="validation_agent",
    instruction="You are a quality assurance specialist. Validate content for accuracy and completeness.",
    tools=[validation_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Complex Workflow Orchestrator
# -------------------------------
class ComplexWorkflowOrchestrator:
    """
    Orchestrates complex workflows combining all patterns.
    """
    
    def __init__(self):
        self.agents = {
            "research": research_agent,
            "analysis": analysis_agent,
            "report": report_agent,
            "validation": validation_agent
        }
        self.workflow_results = {}
    
    async def run_complex_workflow(self, topics: List[str], max_iterations: int = 3) -> Dict[str, Any]:
        """
        Run a complex workflow with multiple patterns.
        """
        print("🚀 COMPLEX WORKFLOW STARTING")
        print("=" * 60)
        print(f"Topics: {topics}")
        print(f"Max Iterations: {max_iterations}")
        print("=" * 60)
        
        start_time = time.time()
        
        # Phase 1: Parallel Research (Parallel Processing)
        print("\n📋 PHASE 1: PARALLEL RESEARCH")
        print("-" * 40)
        research_results = await self._parallel_research(topics)
        
        # Phase 2: Sequential Analysis (Sequence Processing)
        print("\n📋 PHASE 2: SEQUENTIAL ANALYSIS")
        print("-" * 40)
        analysis_results = await self._sequential_analysis(research_results)
        
        # Phase 3: Iterative Improvement (Loop Processing)
        print("\n📋 PHASE 3: ITERATIVE IMPROVEMENT")
        print("-" * 40)
        improved_results = await self._iterative_improvement(analysis_results, max_iterations)
        
        # Phase 4: Final Validation (Sub-agent Delegation)
        print("\n📋 PHASE 4: FINAL VALIDATION")
        print("-" * 40)
        final_results = await self._final_validation(improved_results)
        
        end_time = time.time()
        total_time = end_time - start_time
        
        self.workflow_results = {
            "research_results": research_results,
            "analysis_results": analysis_results,
            "improved_results": improved_results,
            "final_results": final_results,
            "total_time": total_time,
            "topics_processed": len(topics)
        }
        
        print(f"\n🎉 WORKFLOW COMPLETED in {total_time:.2f} seconds")
        return self.workflow_results
    
    async def _parallel_research(self, topics: List[str]) -> Dict[str, str]:
        """
        Phase 1: Parallel research across multiple topics.
        """
        print("🔍 Running parallel research...")
        
        # Create tasks for parallel execution
        tasks = []
        for topic in topics:
            task = self._research_single_topic(topic)
            tasks.append(task)
        
        # Run all research tasks in parallel
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        research_results = {}
        for i, topic in enumerate(topics):
            if i < len(results) and not isinstance(results[i], Exception):
                research_results[topic] = results[i]
                print(f"✅ Research completed for: {topic}")
            else:
                research_results[topic] = f"Error researching: {topic}"
                print(f"❌ Research failed for: {topic}")
        
        return research_results
    
    async def _research_single_topic(self, topic: str) -> str:
        """
        Research a single topic.
        """
        async for response in self.agents["research"].run_live(f"Research this topic: {topic}"):
            if hasattr(response, 'text'):
                return response.text
    
    async def _sequential_analysis(self, research_results: Dict[str, str]) -> Dict[str, str]:
        """
        Phase 2: Sequential analysis of research results.
        """
        print("📊 Running sequential analysis...")
        
        analysis_results = {}
        for topic, research_data in research_results.items():
            print(f"🔍 Analyzing: {topic}")
            
            async for response in self.agents["analysis"].run_live(f"Analyze this research: {research_data}"):
                if hasattr(response, 'text'):
                    analysis_results[topic] = response.text
                    print(f"✅ Analysis completed for: {topic}")
                    break
        
        return analysis_results
    
    async def _iterative_improvement(self, analysis_results: Dict[str, str], max_iterations: int) -> Dict[str, str]:
        """
        Phase 3: Iterative improvement loop.
        """
        print("🔄 Running iterative improvement...")
        
        improved_results = {}
        
        for topic, analysis in analysis_results.items():
            print(f"\n🔄 Improving analysis for: {topic}")
            current_analysis = analysis
            iteration = 1
            
            while iteration <= max_iterations:
                print(f"  Iteration {iteration}/{max_iterations}")
                
                # Improve the analysis
                async for response in self.agents["analysis"].run_live(f"Improve this analysis: {current_analysis}"):
                    if hasattr(response, 'text'):
                        improved_analysis = response.text
                        print(f"  ✅ Improved analysis")
                        break
                
                current_analysis = improved_analysis
                iteration += 1
            
            improved_results[topic] = current_analysis
            print(f"✅ Final improved analysis for: {topic}")
        
        return improved_results
    
    async def _final_validation(self, improved_results: Dict[str, str]) -> Dict[str, str]:
        """
        Phase 4: Final validation using sub-agent delegation.
        """
        print("✅ Running final validation...")
        
        final_results = {}
        
        for topic, analysis in improved_results.items():
            print(f"🔍 Validating: {topic}")
            
            async for response in self.agents["validation"].run_live(f"Validate this analysis: {analysis}"):
                if hasattr(response, 'text'):
                    validation_result = response.text
                    print(f"✅ Validation completed for: {topic}")
                    break
            
            # Generate final report
            async for response in self.agents["report"].run_live(f"Generate final report for: {topic} - Analysis: {analysis} - Validation: {validation_result}"):
                if hasattr(response, 'text'):
                    final_report = response.text
                    final_results[topic] = final_report
                    print(f"📄 Final report generated for: {topic}")
                    break
        
        return final_results
    
    def get_workflow_summary(self) -> Dict[str, Any]:
        """
        Get a summary of the workflow execution.
        """
        if not self.workflow_results:
            return {"error": "No workflow results available"}
        
        return {
            "total_time": self.workflow_results.get("total_time", 0),
            "topics_processed": self.workflow_results.get("topics_processed", 0),
            "phases_completed": 4,
            "final_reports": len(self.workflow_results.get("final_results", {})),
            "workflow_status": "completed"
        }

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("=== Complex Workflow Example ===")
    print("This demonstrates a sophisticated workflow combining:")
    print("- Sub-agents (specialized agents)")
    print("- Sequences (step-by-step processing)")
    print("- Loops (iterative improvement)")
    print("- Parallel processing (concurrent execution)")
    
    # Example topics to process
    topics = [
        "Artificial Intelligence Trends",
        "Climate Change Solutions",
        "Space Exploration Advances"
    ]
    
    async def run_complex_example():
        # Create orchestrator
        orchestrator = ComplexWorkflowOrchestrator()
        
        # Run complex workflow
        results = await orchestrator.run_complex_workflow(topics, max_iterations=2)
        
        # Display results
        print("\n📊 WORKFLOW RESULTS:")
        print("=" * 60)
        
        for topic, final_report in results["final_results"].items():
            print(f"\n📄 FINAL REPORT: {topic}")
            print("-" * 40)
            print(final_report[:200] + "..." if len(final_report) > 200 else final_report)
        
        # Display summary
        summary = orchestrator.get_workflow_summary()
        print(f"\n🎯 WORKFLOW SUMMARY:")
        print(f"Total Time: {summary['total_time']:.2f} seconds")
        print(f"Topics Processed: {summary['topics_processed']}")
        print(f"Phases Completed: {summary['phases_completed']}")
        print(f"Final Reports: {summary['final_reports']}")
        print(f"Status: {summary['workflow_status']}")
    
    asyncio.run(run_complex_example())
