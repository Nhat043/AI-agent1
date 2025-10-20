# memory/conversation_memory.py
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class ConversationMemory:
    """Manages conversation history and context."""
    
    def __init__(self, max_history: int = 10):
        self.max_history = max_history
        self.conversation_history: List[Dict] = []
        self.memory_file = "conversation_memory.json"
        self._load_memory()
    
    def add_interaction(self, user_query: str, agent_response: str, search_tool_used: str = None):
        """Add a new interaction to the conversation history."""
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_query": user_query,
            "agent_response": agent_response,
            "search_tool_used": search_tool_used,
            "context": self._extract_context(user_query, agent_response)
        }
        
        self.conversation_history.append(interaction)
        
        # Keep only the last max_history interactions
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]
        
        self._save_memory()
    
    def get_recent_context(self, n: int = 3) -> str:
        """Get recent conversation context."""
        recent = self.conversation_history[-n:] if len(self.conversation_history) >= n else self.conversation_history
        
        context = "Recent conversation context:\n"
        for interaction in recent:
            context += f"User: {interaction['user_query']}\n"
            context += f"Agent: {interaction['agent_response'][:100]}...\n\n"
        
        return context
    
    def get_user_preferences(self) -> Dict:
        """Extract user preferences from conversation history."""
        preferences = {
            "topics_of_interest": [],
            "search_patterns": [],
            "preferred_response_style": "concise"
        }
        
        # Analyze conversation history for patterns
        for interaction in self.conversation_history:
            # Extract topics
            if "capital" in interaction['user_query'].lower():
                preferences["topics_of_interest"].append("geography")
            if "weather" in interaction['user_query'].lower():
                preferences["topics_of_interest"].append("weather")
            if "president" in interaction['user_query'].lower():
                preferences["topics_of_interest"].append("politics")
        
        # Remove duplicates
        preferences["topics_of_interest"] = list(set(preferences["topics_of_interest"]))
        
        return preferences
    
    def _extract_context(self, query: str, response: str) -> str:
        """Extract key context from the interaction."""
        context_parts = []
        
        # Extract entities (simple approach)
        if "capital" in query.lower():
            context_parts.append("geography_question")
        if "weather" in query.lower():
            context_parts.append("weather_question")
        if "president" in query.lower():
            context_parts.append("politics_question")
        
        return " ".join(context_parts)
    
    def _load_memory(self):
        """Load conversation memory from file."""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r') as f:
                    self.conversation_history = json.load(f)
        except Exception as e:
            print(f"Failed to load conversation memory: {e}")
            self.conversation_history = []
    
    def _save_memory(self):
        """Save conversation memory to file."""
        try:
            with open(self.memory_file, 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
        except Exception as e:
            print(f"Failed to save conversation memory: {e}")
    
    def clear_memory(self):
        """Clear conversation history."""
        self.conversation_history = []
        self._save_memory()

# Global memory instance
conversation_memory = ConversationMemory()
