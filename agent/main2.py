from google.adk import Agent
from google.adk.tools import google_search

import sys

sys.path.append("..")

root_agent = Agent(
    name="google_search_agent",
    description="an agent that can search the web for information",
    model="gemini-2.0-flash-001",   
    instruction="you are a helpful assistant that can search the web for information",
    tools=[google_search]
)