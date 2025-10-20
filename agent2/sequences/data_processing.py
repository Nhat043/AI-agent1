# sequences/data_processing.py
"""
Sequence Example: Data Processing Pipeline

This demonstrates sequential workflows where each step depends on the previous one.
"""

import os
import asyncio
from typing import List, Dict, Any
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.genai import types

load_dotenv()

# -------------------------------
# Step 1: Data Input
# -------------------------------
def input_data(data_source: str) -> str:
    """
    Step 1: Input data from various sources.
    """
    return f"Data input from: {data_source}"

input_tool = FunctionTool(func=input_data)

input_agent = Agent(
    model="gemini-2.5-flash",
    name="input_agent",
    instruction="You are responsible for data input. Validate and prepare data for processing.",
    tools=[input_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Step 2: Data Cleaning
# -------------------------------
def clean_data(raw_data: str) -> str:
    """
    Step 2: Clean and validate data.
    """
    return f"Cleaned data: {raw_data} - Removed duplicates, fixed formatting"

clean_tool = FunctionTool(func=clean_data)

cleaning_agent = Agent(
    model="gemini-2.5-flash", 
    name="cleaning_agent",
    instruction="You are a data cleaning specialist. Remove duplicates, fix formatting, validate data quality.",
    tools=[clean_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Step 3: Data Transformation
# -------------------------------
def transform_data(cleaned_data: str) -> str:
    """
    Step 3: Transform data into required format.
    """
    return f"Transformed data: {cleaned_data} - Converted to structured format"

transform_tool = FunctionTool(func=transform_data)

transformation_agent = Agent(
    model="gemini-2.5-flash",
    name="transformation_agent", 
    instruction="You are a data transformation expert. Convert data into the required format and structure.",
    tools=[transform_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# -------------------------------
# Step 4: Data Analysis
# -------------------------------
def analyze_processed_data(transformed_data: str) -> str:
    """
    Step 4: Analyze the processed data.
    """
    return f"Analysis results: {transformed_data} - Generated insights and statistics"

analysis_tool = FunctionTool(func=analyze_processed_data)

analysis_agent = Agent(
    model="gemini-2.5-flash",
    name="analysis_agent",
    instruction="You are a data analyst. Extract insights, patterns, and statistics from processed data.",
    tools=[analysis_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.3)
)

# -------------------------------
# Step 5: Output Generation
# -------------------------------
def generate_output(analysis_results: str) -> str:
    """
    Step 5: Generate final output/report.
    """
    return f"Final output: {analysis_results} - Report generated successfully"

output_tool = FunctionTool(func=generate_output)

output_agent = Agent(
    model="gemini-2.5-flash",
    name="output_agent",
    instruction="You are responsible for generating final outputs. Create reports, summaries, and deliverables.",
    tools=[output_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# -------------------------------
# Sequence Orchestrator
# -------------------------------
class DataProcessingSequence:
    """
    Orchestrates the sequential data processing pipeline.
    """
    
    def __init__(self):
        self.steps = [
            ("input", input_agent),
            ("cleaning", cleaning_agent), 
            ("transformation", transformation_agent),
            ("analysis", analysis_agent),
            ("output", output_agent)
        ]
        self.results = {}
    
    async def run_sequence(self, initial_data: str) -> Dict[str, Any]:
        """
        Run the complete data processing sequence.
        """
        print("🔄 Starting Data Processing Sequence...")
        print("=" * 50)
        
        current_data = initial_data
        
        for step_name, agent in self.steps:
            print(f"📋 Step: {step_name.upper()}")
            print(f"Processing: {current_data[:100]}...")
            
            # Run the agent for this step
            async for response in agent.run_live(f"Process this data: {current_data}"):
                if hasattr(response, 'text'):
                    step_result = response.text
                    self.results[step_name] = step_result
                    current_data = step_result
                    print(f"✅ Result: {step_result[:100]}...")
                    break
            
            print("-" * 30)
        
        print("🎉 Sequence completed successfully!")
        return self.results
    
    def get_step_result(self, step_name: str) -> str:
        """Get result from a specific step."""
        return self.results.get(step_name, "Step not completed")
    
    def get_final_result(self) -> str:
        """Get the final output."""
        return self.results.get("output", "No output generated")

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("=== Sequential Data Processing Pipeline ===")
    print("This example shows how to chain agents in sequence.")
    print("Each step depends on the output of the previous step.")
    print("\nSteps:")
    print("1. Input → 2. Cleaning → 3. Transformation → 4. Analysis → 5. Output")
    
    # Example data to process
    sample_data = "Raw data: user_id, name, email, age, city, purchase_amount, date"
    
    print(f"\n📊 Sample Data: {sample_data}")
    
    # Create and run the sequence
    sequence = DataProcessingSequence()
    
    async def run_example():
        results = await sequence.run_sequence(sample_data)
        
        print("\n📋 SEQUENCE RESULTS:")
        print("=" * 50)
        for step, result in results.items():
            print(f"{step.upper()}: {result}")
        
        print(f"\n🎯 FINAL OUTPUT: {sequence.get_final_result()}")
    
    asyncio.run(run_example())
