import os
from datetime import date
from dotenv import load_dotenv
from google.genai import types
from google.adk.agents import Agent

# Load environment variables from .env
load_dotenv()

# Import your tools and prompt
from agent.tool.enhanced_search_tool import enhanced_search_tool
from agent.prompt.search_prompt import return_search_prompt
from agent.memory.conversation_memory import conversation_memory
from google.adk.tools import google_search

today = date.today()

# -------------------------------
# Enhanced Agent with Memory
# -------------------------------
def create_enhanced_agent():
    """Create an enhanced agent with memory and better search capabilities."""
    
    # Get conversation context
    recent_context = conversation_memory.get_recent_context(3)
    user_preferences = conversation_memory.get_user_preferences()
    
    # Enhanced instruction with context
    enhanced_instruction = f"""
{return_search_prompt()}

CONVERSATION CONTEXT:
{recent_context}

USER PREFERENCES:
- Topics of interest: {', '.join(user_preferences['topics_of_interest']) if user_preferences['topics_of_interest'] else 'None detected'}
- Response style: {user_preferences['preferred_response_style']}

Remember to:
1. Use context from previous conversations
2. Provide personalized responses based on user interests
3. Maintain conversation flow
"""
    
    return Agent(
        model=os.getenv("SEARCH_AGENT_MODEL", "gemini-2.5-flash"),
        name="enhanced_search_agent",
        instruction=enhanced_instruction,
        global_instruction=f"Today's date: {today}. You are an enhanced AI search agent with memory and context awareness.",
        tools=[enhanced_search_tool, google_search],
        generate_content_config=types.GenerateContentConfig(temperature=0.2)
    )

# Create the enhanced agent
root_agent = create_enhanced_agent()

# ADK expects this variable name for web interface
agent = root_agent

# -------------------------------
# Enhanced Interactive Console
# -------------------------------
if __name__ == "__main__":
    print("=== Enhanced AI Search Agent with Memory ===")
    print("Type 'clear' to clear conversation memory")
    print("Type 'preferences' to see your preferences")
    print("Type 'exit' to quit\n")
    
    while True:
        user_query = input("\nEnter your search query: ")
        
        if user_query.lower() in ["exit", "quit"]:
            break
        elif user_query.lower() == "clear":
            conversation_memory.clear_memory()
            print("Conversation memory cleared!")
            continue
        elif user_query.lower() == "preferences":
            prefs = conversation_memory.get_user_preferences()
            print(f"Your preferences: {prefs}")
            continue

        # Run the agent using run_live
        import asyncio
        async def run_query():
            response_text = ""
            search_tool_used = None
            
            async for response in root_agent.run_live(user_query):
                if hasattr(response, 'text'):
                    response_text = response.text
                # Track which tool was used (simplified detection)
                if "search_local" in str(response) or "enhanced_search" in str(response):
                    search_tool_used = "local"
                elif "google_search" in str(response):
                    search_tool_used = "internet"
            
            # Add to conversation memory
            conversation_memory.add_interaction(
                user_query=user_query,
                agent_response=response_text,
                search_tool_used=search_tool_used
            )
            
            print("\nAgent Response:")
            print(response_text)
        
        asyncio.run(run_query())
