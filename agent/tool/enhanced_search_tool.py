# tools/enhanced_search_tool.py
from google.adk.tools import FunctionTool
from dotenv import load_dotenv
import os
import json
from datetime import datetime
from typing import Dict, List, Tuple

# Load environment variables from .env
load_dotenv()

# -------------------------------
# Enhanced Local Database with Metadata
# -------------------------------
enhanced_mock_db = {
    # Technology topics
    "google adk": {
        "content": "Google ADK (Agent Development Kit) helps you build AI agents using Google's GenAI tools.",
        "category": "technology",
        "confidence": 0.95,
        "last_updated": "2024-01-01"
    },
    "python": {
        "content": "Python is a programming language that lets you work quickly and integrate systems effectively.",
        "category": "technology", 
        "confidence": 0.98,
        "last_updated": "2024-01-01"
    },
    "ai agent": {
        "content": "An AI agent is a system that can perceive its environment and act intelligently.",
        "category": "technology",
        "confidence": 0.92,
        "last_updated": "2024-01-01"
    },
    
    # Geography
    "vietnam": {
        "content": "Vietnam is a country in Southeast Asia.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "capital of vietnam": {
        "content": "The capital of Vietnam is Hanoi.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "hanoi": {
        "content": "Hanoi is the capital city of Vietnam, located in the northern part of the country.",
        "category": "geography",
        "confidence": 0.98,
        "last_updated": "2024-01-01"
    },
    "vietnam capital": {
        "content": "The capital of Vietnam is Hanoi.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    
    "france": {
        "content": "France is a country in Western Europe.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "capital of france": {
        "content": "The capital of France is Paris.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "paris": {
        "content": "Paris is the capital city of France.",
        "category": "geography",
        "confidence": 0.98,
        "last_updated": "2024-01-01"
    },
    "france capital": {
        "content": "The capital of France is Paris.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    
    "japan": {
        "content": "Japan is an island country in East Asia.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "capital of japan": {
        "content": "The capital of Japan is Tokyo.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    "tokyo": {
        "content": "Tokyo is the capital city of Japan.",
        "category": "geography",
        "confidence": 0.98,
        "last_updated": "2024-01-01"
    },
    "japan capital": {
        "content": "The capital of Japan is Tokyo.",
        "category": "geography",
        "confidence": 0.99,
        "last_updated": "2024-01-01"
    },
    
    # General knowledge
    "capital": {
        "content": "A capital is the city or town that serves as the seat of government for a country, state, or other political entity.",
        "category": "general",
        "confidence": 0.95,
        "last_updated": "2024-01-01"
    },
    "country": {
        "content": "A country is a distinct territorial body or political entity.",
        "category": "general",
        "confidence": 0.95,
        "last_updated": "2024-01-01"
    }
}

# -------------------------------
# Enhanced Search Function with Confidence Scoring
# -------------------------------
def enhanced_search(query: str) -> str:
    """
    Enhanced search with confidence scoring and better ranking.
    
    Args:
        query (str): The search query to look up
        
    Returns:
        str: Search results with confidence information
    """
    query_lower = query.lower()
    
    # Track search analytics
    search_log = {
        "query": query,
        "timestamp": datetime.now().isoformat(),
        "results": []
    }
    
    # 1️⃣ Check exact matches (highest confidence)
    for key, data in enhanced_mock_db.items():
        if key == query_lower.strip():
            result = {
                "content": data["content"],
                "confidence": data["confidence"],
                "category": data["category"],
                "match_type": "exact"
            }
            search_log["results"].append(result)
            return _format_result(result, search_log)
    
    # 2️⃣ Check substring matches (prioritize longer/more specific keys)
    sorted_keys = sorted(enhanced_mock_db.keys(), key=len, reverse=True)
    for key in sorted_keys:
        if key in query_lower:
            data = enhanced_mock_db[key]
            # Calculate confidence based on match length and original confidence
            match_confidence = data["confidence"] * (len(key) / len(query_lower))
            result = {
                "content": data["content"],
                "confidence": min(match_confidence, 0.95),  # Cap at 0.95 for substring matches
                "category": data["category"],
                "match_type": "substring"
            }
            search_log["results"].append(result)
            return _format_result(result, search_log)
    
    # 3️⃣ Check partial word matches (lower confidence)
    for key, data in enhanced_mock_db.items():
        key_words = key.split()
        if len(key_words) > 1:  # Only check multi-word keys
            matches = sum(1 for word in key_words if word in query_lower)
            if matches >= 2:  # Require at least 2 word matches
                # Lower confidence for partial matches
                partial_confidence = data["confidence"] * 0.7
                result = {
                    "content": data["content"],
                    "confidence": partial_confidence,
                    "category": data["category"],
                    "match_type": "partial"
                }
                search_log["results"].append(result)
                return _format_result(result, search_log)
    
    # 4️⃣ No local results found
    search_log["results"] = []
    return f"Could not find information about '{query}' in the local database. Please try asking the agent to search the internet for this information."

def _format_result(result: Dict, search_log: Dict) -> str:
    """Format the search result with confidence information."""
    confidence_percent = int(result["confidence"] * 100)
    match_type = result["match_type"]
    
    # Log the search for analytics
    _log_search(search_log)
    
    return f"{result['content']}\n\n[Confidence: {confidence_percent}% | Match: {match_type} | Category: {result['category']}]"

def _log_search(search_log: Dict):
    """Log search analytics to a file."""
    try:
        log_file = "search_analytics.json"
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                logs = json.load(f)
        else:
            logs = []
        
        logs.append(search_log)
        
        with open(log_file, 'w') as f:
            json.dump(logs, f, indent=2)
    except Exception as e:
        print(f"Failed to log search analytics: {e}")

# -------------------------------
# Wrap as a FunctionTool for ADK Agent
# -------------------------------
enhanced_search_tool = FunctionTool(func=enhanced_search)
