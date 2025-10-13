import os
from datetime import date
from dotenv import load_dotenv
from google.genai import types
from google.adk.agents import Agent

# Load environment variables from .env
load_dotenv()

# Import your tools and prompt
from agent.tool.search_tool import search_tool
from agent.prompt.search_prompt import return_search_prompt
from google.adk.tools import google_search

today = date.today()

# -------------------------------
# Define the root agent
# -------------------------------
root_agent = Agent(
    model=os.getenv("SEARCH_AGENT_MODEL", "gemini-2.5-flash"),
    name="root_agent",  # ADK expects this variable for CLI/Web
    instruction=return_search_prompt(),
    global_instruction=f"Today's date: {today}. You are a smart search agent with access to both local knowledge and internet search.",
    tools=[search_tool, google_search],
    generate_content_config=types.GenerateContentConfig(temperature=0.2)
)

# -------------------------------
# Optional: interactive console run
# -------------------------------
if __name__ == "__main__":
    print("=== AI Search Agent ===")
    while True:
        user_query = input("\nEnter your search query (or 'exit' to quit): ")
        if user_query.lower() in ["exit", "quit"]:
            break

        # Run the agent using run_live
        import asyncio
        async def run_query():
            async for response in root_agent.run_live(user_query):
                if hasattr(response, 'text'):
                    print("\nAgent Response:")
                    print(response.text)
                    break
        
        asyncio.run(run_query())
