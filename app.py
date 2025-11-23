import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import Tool
from persona_tool import detect_persona
from kb_tool import get_kb

# ---- Load environment variables ----
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("❌ GOOGLE_API_KEY not found. Please set it in .env file.")

# ---- Create tools ----
persona_tool = Tool(
    name="PersonaDetection",
    description="Detects user's persona based on message.",
    func=detect_persona
)

kb_tool = Tool(
    name="KnowledgeRetrieval",
    description="Retrieves relevant KB info.",
    func=get_kb
)

# ---- Create the agent ----
agent = Agent(
    name="PersonaSupportAgent",
    model="gemini-1.5-pro",
    tools=[persona_tool, kb_tool],
    instruction="You are an empathetic support agent. Detect persona and reply in the right tone.",
    memory=True,
    api_key=api_key   # uses key loaded from .env
)

# ---- Chat loop ----
print("🤖 Persona-Adaptive Support Agent (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Agent: Goodbye 👋")
        break

    response = agent.run({"message": user_input})
    print("Agent:", response, "\n")
