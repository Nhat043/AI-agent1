# loops/batch_processing.py
"""
Loop Example: Batch Processing with Iterative Agents

This demonstrates how to use loops for batch processing,
where the same agent processes multiple items iteratively.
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
# Processing Agent (Used in Loop)
# -------------------------------
def process_item(item: str, batch_id: int) -> str:
    """
    Process a single item in the batch.
    """
    return f"Processed item '{item}' in batch {batch_id} - Status: Complete"

processing_tool = FunctionTool(func=process_item)

processing_agent = Agent(
    model="gemini-2.5-flash",
    name="processing_agent",
    instruction="You are a batch processing specialist. Process each item efficiently and consistently.",
    tools=[processing_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Validation Agent (Used in Loop)
# -------------------------------
def validate_item(processed_item: str) -> str:
    """
    Validate a processed item.
    """
    return f"Validation result for: {processed_item} - Status: Valid"

validation_tool = FunctionTool(func=validate_item)

validation_agent = Agent(
    model="gemini-2.5-flash",
    name="validation_agent", 
    instruction="You are a quality assurance specialist. Validate processed items for accuracy and completeness.",
    tools=[validation_tool],
    generate_content_config=types.GenerateContentConfig(temperature=0.1)
)

# -------------------------------
# Loop Orchestrator
# -------------------------------
class BatchProcessor:
    """
    Handles batch processing with loops.
    """
    
    def __init__(self, batch_size: int = 5):
        self.batch_size = batch_size
        self.results = []
        self.errors = []
    
    async def process_batch(self, items: List[str]) -> Dict[str, Any]:
        """
        Process a batch of items using loops.
        """
        print(f"🔄 Processing batch of {len(items)} items...")
        print("=" * 50)
        
        batch_results = []
        
        # Loop through each item
        for i, item in enumerate(items, 1):
            print(f"📋 Processing item {i}/{len(items)}: {item}")
            
            try:
                # Step 1: Process the item
                async for response in processing_agent.run_live(f"Process this item: {item}"):
                    if hasattr(response, 'text'):
                        processed_result = response.text
                        print(f"✅ Processed: {processed_result}")
                        break
                
                # Step 2: Validate the processed item
                async for response in validation_agent.run_live(f"Validate this processed item: {processed_result}"):
                    if hasattr(response, 'text'):
                        validation_result = response.text
                        print(f"✅ Validated: {validation_result}")
                        break
                
                # Store results
                item_result = {
                    "item": item,
                    "processed": processed_result,
                    "validated": validation_result,
                    "status": "success"
                }
                batch_results.append(item_result)
                self.results.append(item_result)
                
            except Exception as e:
                error_result = {
                    "item": item,
                    "error": str(e),
                    "status": "error"
                }
                self.errors.append(error_result)
                print(f"❌ Error processing {item}: {e}")
            
            print("-" * 30)
        
        return {
            "batch_results": batch_results,
            "total_processed": len(batch_results),
            "total_errors": len(self.errors),
            "success_rate": len(batch_results) / len(items) * 100
        }
    
    async def process_multiple_batches(self, all_items: List[str]) -> Dict[str, Any]:
        """
        Process multiple batches in sequence.
        """
        print(f"🔄 Processing {len(all_items)} items in batches of {self.batch_size}")
        print("=" * 60)
        
        all_results = []
        batch_number = 1
        
        # Split items into batches
        for i in range(0, len(all_items), self.batch_size):
            batch = all_items[i:i + self.batch_size]
            print(f"\n📦 BATCH {batch_number}")
            print(f"Items: {batch}")
            
            batch_result = await self.process_batch(batch)
            batch_result["batch_number"] = batch_number
            all_results.append(batch_result)
            
            batch_number += 1
        
        return {
            "all_batches": all_results,
            "total_batches": len(all_results),
            "total_items": len(all_items)
        }
    
    def get_summary(self) -> Dict[str, Any]:
        """Get processing summary."""
        return {
            "total_processed": len(self.results),
            "total_errors": len(self.errors),
            "success_rate": len(self.results) / (len(self.results) + len(self.errors)) * 100 if (len(self.results) + len(self.errors)) > 0 else 0
        }

# -------------------------------
# Conditional Loop Example
# -------------------------------
class ConditionalProcessor:
    """
    Demonstrates conditional loops based on processing results.
    """
    
    def __init__(self):
        self.max_iterations = 10
        self.results = []
    
    async def process_until_condition(self, initial_data: str, target_quality: float = 0.9) -> Dict[str, Any]:
        """
        Process data iteratively until a condition is met.
        """
        print(f"🔄 Conditional Processing - Target Quality: {target_quality}")
        print("=" * 50)
        
        current_data = initial_data
        iteration = 1
        
        while iteration <= self.max_iterations:
            print(f"📋 Iteration {iteration}/{self.max_iterations}")
            print(f"Processing: {current_data[:100]}...")
            
            # Process the data
            async for response in processing_agent.run_live(f"Improve this data: {current_data}"):
                if hasattr(response, 'text'):
                    improved_data = response.text
                    print(f"✅ Improved: {improved_data[:100]}...")
                    break
            
            # Check quality (simulated)
            quality_score = self._calculate_quality(improved_data)
            print(f"📊 Quality Score: {quality_score:.2f}")
            
            # Store result
            self.results.append({
                "iteration": iteration,
                "data": improved_data,
                "quality": quality_score
            })
            
            # Check if condition is met
            if quality_score >= target_quality:
                print(f"🎉 Target quality reached! ({quality_score:.2f} >= {target_quality})")
                break
            
            current_data = improved_data
            iteration += 1
            print("-" * 30)
        
        return {
            "final_data": current_data,
            "iterations": iteration,
            "final_quality": self.results[-1]["quality"] if self.results else 0,
            "target_reached": self.results[-1]["quality"] >= target_quality if self.results else False
        }
    
    def _calculate_quality(self, data: str) -> float:
        """Simulate quality calculation."""
        # Simple quality metric based on data length and content
        base_quality = min(len(data) / 200, 1.0)  # Longer data = higher quality
        return min(base_quality + 0.1, 1.0)  # Add some randomness

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("=== Loop Processing Examples ===")
    print("This demonstrates different types of loops in agent processing.")
    
    # Example 1: Batch Processing
    print("\n1️⃣ BATCH PROCESSING LOOP")
    print("=" * 40)
    
    sample_items = [
        "Document 1: Financial Report",
        "Document 2: User Manual", 
        "Document 3: Technical Spec",
        "Document 4: Marketing Material",
        "Document 5: Legal Contract",
        "Document 6: Product Catalog",
        "Document 7: Training Guide"
    ]
    
    batch_processor = BatchProcessor(batch_size=3)
    
    async def run_batch_example():
        results = await batch_processor.process_multiple_batches(sample_items)
        
        print("\n📊 BATCH PROCESSING RESULTS:")
        print("=" * 50)
        for batch in results["all_batches"]:
            print(f"Batch {batch['batch_number']}: {batch['total_processed']} items, {batch['success_rate']:.1f}% success")
        
        summary = batch_processor.get_summary()
        print(f"\n🎯 OVERALL SUMMARY:")
        print(f"Total Processed: {summary['total_processed']}")
        print(f"Total Errors: {summary['total_errors']}")
        print(f"Success Rate: {summary['success_rate']:.1f}%")
    
    # Example 2: Conditional Loop
    print("\n2️⃣ CONDITIONAL LOOP")
    print("=" * 40)
    
    conditional_processor = ConditionalProcessor()
    
    async def run_conditional_example():
        initial_data = "Raw data needs improvement"
        results = await conditional_processor.process_until_condition(initial_data, target_quality=0.8)
        
        print(f"\n📊 CONDITIONAL PROCESSING RESULTS:")
        print(f"Final Data: {results['final_data']}")
        print(f"Iterations: {results['iterations']}")
        print(f"Final Quality: {results['final_quality']:.2f}")
        print(f"Target Reached: {results['target_reached']}")
    
    # Run examples
    asyncio.run(run_batch_example())
    asyncio.run(run_conditional_example())
