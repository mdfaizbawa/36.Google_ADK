from dotenv import load_dotenv

load_dotenv()

from google.adk.agents import Agent


# -----------------------------
# Tool Function
# -----------------------------
def multiply(a:int, b:int) -> int:
    """
    Multiply two integers.
    """
    return a * b

# -----------------------------
# Root Agent
# -----------------------------
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

root_agent=LlmAgent(
    model=LiteLlm(
        model="openai/gpt-4o-mini"
    ),
    name="openai_agent",

    instruction="""
You are a helpful Math AI assistant.
""",
    tools=[multiply]
)


