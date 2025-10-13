# tools/search_tool.py
from google.adk.tools import FunctionTool, google_search
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()
model_name = os.getenv("SEARCH_AGENT_MODEL")
print(f"Using model: {model_name}")

# -------------------------------
# Local mock database
# -------------------------------
mock_db = {
    # Technology topics
    "google adk": "Google ADK (Agent Development Kit) helps you build AI agents using Google's GenAI tools.",
    "python": "Python is a programming language that lets you work quickly and integrate systems effectively.",
    "ai agent": "An AI agent is a system that can perceive its environment and act intelligently.",
    
    # Geography
    "vietnam": "Vietnam is a country in Southeast Asia.",
    "capital of vietnam": "The capital of Vietnam is Hanoi.",
    "hanoi": "Hanoi is the capital city of Vietnam, located in the northern part of the country.",
    "vietnam capital": "The capital of Vietnam is Hanoi.",
    
    "france": "France is a country in Western Europe.",
    "capital of france": "The capital of France is Paris.",
    "paris": "Paris is the capital city of France.",
    "france capital": "The capital of France is Paris.",
    
    "japan": "Japan is an island country in East Asia.",
    "capital of japan": "The capital of Japan is Tokyo.",
    "tokyo": "Tokyo is the capital city of Japan.",
    "japan capital": "The capital of Japan is Tokyo.",
    
    # General knowledge
    "capital": "A capital is the city or town that serves as the seat of government for a country, state, or other political entity.",
    "country": "A country is a distinct territorial body or political entity.",
}


# -------------------------------
# Search function: local database with improved logic
# -------------------------------
def search_local(query: str):
    """
    Search local mock database first; if not found, search the internet using Google.
    
    Args:
        query (str): The search query to look up
        
    Returns:
        str: Search results from local database or Google search
    """
    query_lower = query.lower()

    # 1️⃣ Check exact matches in mock_db (highest priority)
    for key, value in mock_db.items():
        if key == query_lower.strip():
            return value

    # 2️⃣ Check if query contains any key (prioritize longer/more specific keys)
    # Sort keys by length (longer first) to prioritize more specific matches
    sorted_keys = sorted(mock_db.keys(), key=len, reverse=True)
    for key in sorted_keys:
        if key in query_lower:
            return mock_db[key]

    # 3️⃣ Check partial word matches (only for specific multi-word combinations)
    # Skip single words to avoid false positives like "capital" matching "president"
    for key, value in mock_db.items():
        key_words = key.split()
        if len(key_words) > 1:  # Only check multi-word keys
            # Check if at least 2 words from the key are in the query
            matches = sum(1 for word in key_words if word in query_lower)
            if matches >= 2:  # Require at least 2 word matches for multi-word keys
                return value

    # 4️⃣ Fallback message - suggest using internet search
    return f"Could not find information about '{query}' in the local database. Please try asking the agent to search the internet for this information."
# -------------------------------
# Wrap as a FunctionTool for ADK Agent
# -------------------------------
search_tool = FunctionTool(func=search_local)