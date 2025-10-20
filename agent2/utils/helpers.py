# utils/helpers.py
"""
Utility functions for ADK agent patterns.
"""

import asyncio
import time
from typing import List, Dict, Any, Callable
from google.adk.agents import Agent

class AgentHelper:
    """
    Helper class for common agent operations.
    """
    
    @staticmethod
    async def run_agent_with_timeout(agent: Agent, query: str, timeout: int = 30) -> str:
        """
        Run an agent with a timeout.
        """
        try:
            async with asyncio.timeout(timeout):
                async for response in agent.run_live(query):
                    if hasattr(response, 'text'):
                        return response.text
        except asyncio.TimeoutError:
            return f"Agent timeout after {timeout} seconds"
        except Exception as e:
            return f"Agent error: {str(e)}"
    
    @staticmethod
    async def run_agents_parallel(agents: List[Agent], queries: List[str]) -> List[str]:
        """
        Run multiple agents in parallel.
        """
        tasks = []
        for agent, query in zip(agents, queries):
            task = AgentHelper.run_agent_with_timeout(agent, query)
            tasks.append(task)
        
        return await asyncio.gather(*tasks, return_exceptions=True)
    
    @staticmethod
    async def run_agents_sequence(agents: List[Agent], queries: List[str]) -> List[str]:
        """
        Run multiple agents in sequence.
        """
        results = []
        for agent, query in zip(agents, queries):
            result = await AgentHelper.run_agent_with_timeout(agent, query)
            results.append(result)
        return results

class WorkflowTracker:
    """
    Track workflow execution and performance.
    """
    
    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.steps = []
        self.errors = []
    
    def start(self):
        """Start tracking."""
        self.start_time = time.time()
        self.steps = []
        self.errors = []
    
    def add_step(self, step_name: str, duration: float, status: str = "success"):
        """Add a workflow step."""
        self.steps.append({
            "name": step_name,
            "duration": duration,
            "status": status,
            "timestamp": time.time()
        })
    
    def add_error(self, step_name: str, error: str):
        """Add an error."""
        self.errors.append({
            "step": step_name,
            "error": error,
            "timestamp": time.time()
        })
    
    def end(self):
        """End tracking."""
        self.end_time = time.time()
    
    def get_summary(self) -> Dict[str, Any]:
        """Get workflow summary."""
        total_time = (self.end_time - self.start_time) if self.end_time and self.start_time else 0
        successful_steps = len([s for s in self.steps if s["status"] == "success"])
        
        return {
            "total_time": total_time,
            "total_steps": len(self.steps),
            "successful_steps": successful_steps,
            "failed_steps": len(self.steps) - successful_steps,
            "errors": len(self.errors),
            "success_rate": successful_steps / len(self.steps) * 100 if self.steps else 0
        }

class AgentPool:
    """
    Manage a pool of agents for different tasks.
    """
    
    def __init__(self):
        self.agents = {}
        self.usage_stats = {}
    
    def add_agent(self, name: str, agent: Agent):
        """Add an agent to the pool."""
        self.agents[name] = agent
        self.usage_stats[name] = {"calls": 0, "total_time": 0}
    
    def get_agent(self, name: str) -> Agent:
        """Get an agent from the pool."""
        if name not in self.agents:
            raise ValueError(f"Agent '{name}' not found in pool")
        return self.agents[name]
    
    async def run_agent(self, name: str, query: str) -> str:
        """Run an agent and track usage."""
        if name not in self.agents:
            raise ValueError(f"Agent '{name}' not found in pool")
        
        start_time = time.time()
        agent = self.agents[name]
        
        try:
            result = await AgentHelper.run_agent_with_timeout(agent, query)
            self.usage_stats[name]["calls"] += 1
            self.usage_stats[name]["total_time"] += time.time() - start_time
            return result
        except Exception as e:
            self.usage_stats[name]["calls"] += 1
            return f"Error running agent {name}: {str(e)}"
    
    def get_usage_stats(self) -> Dict[str, Any]:
        """Get usage statistics."""
        return self.usage_stats.copy()
    
    def get_agent_names(self) -> List[str]:
        """Get all agent names."""
        return list(self.agents.keys())

class WorkflowValidator:
    """
    Validate workflow configurations and results.
    """
    
    @staticmethod
    def validate_agent_config(agent: Agent) -> Dict[str, Any]:
        """Validate agent configuration."""
        issues = []
        
        if not agent.name:
            issues.append("Agent name is required")
        
        if not agent.instruction:
            issues.append("Agent instruction is required")
        
        if not agent.tools:
            issues.append("Agent should have at least one tool")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues
        }
    
    @staticmethod
    def validate_workflow_results(results: Dict[str, Any]) -> Dict[str, Any]:
        """Validate workflow results."""
        issues = []
        
        if not results:
            issues.append("No results provided")
        
        if "errors" in results and results["errors"]:
            issues.append(f"Workflow has {len(results['errors'])} errors")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues
        }

# Example usage functions
def create_sample_workflow() -> Dict[str, Any]:
    """Create a sample workflow configuration."""
    return {
        "name": "Sample Workflow",
        "steps": [
            {"name": "input", "agent": "input_agent", "timeout": 30},
            {"name": "process", "agent": "processing_agent", "timeout": 60},
            {"name": "output", "agent": "output_agent", "timeout": 30}
        ],
        "parallel": False,
        "retry_on_error": True,
        "max_retries": 3
    }

def format_workflow_results(results: Dict[str, Any]) -> str:
    """Format workflow results for display."""
    if not results:
        return "No results to display"
    
    formatted = "=== WORKFLOW RESULTS ===\n"
    
    for key, value in results.items():
        if isinstance(value, dict):
            formatted += f"\n{key.upper()}:\n"
            for sub_key, sub_value in value.items():
                formatted += f"  {sub_key}: {sub_value}\n"
        else:
            formatted += f"{key}: {value}\n"
    
    return formatted
