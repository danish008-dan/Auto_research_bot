"""
File Name: main.py

Purpose:
Implements an AUTO tool-selecting, multi-step AI research assistant
using Ollama (LLaMA 3). The system:
1. Plans research steps
2. Automatically selects tools (search / wikipedia)
3. Executes tools
4. Produces structured output
5. Saves concise results to a text file
"""
import json
import re

# Loads environment variables (optional, future use)
from dotenv import load_dotenv

# Local Ollama LLM (FREE, runs on your machine)
from langchain_ollama import ChatOllama

# Used to define structured output schema
from pydantic import BaseModel

# Used to create structured prompts
from langchain_core.prompts import ChatPromptTemplate

# Used to enforce structured JSON output
from langchain_core.output_parsers import PydanticOutputParser

# Import custom tools
from tools import search_tool, wiki_tool, save_tool


# Load environment variables
load_dotenv()


# Initialize local Ollama model
llm = ChatOllama(
    model="llama3",          # Local LLaMA 3 model
    temperature=0.3          # Lower temperature for cleaner JSON
)


''''# Test LLM connection (basic sanity check)
response = llm.invoke("What is the meaning of machine?")
print("\nLLM Test Response:\n", response.content)'''


# -------------------------------
# Define structured response model
# -------------------------------
class ResearchResponse(BaseModel):
    """
    Defines the expected structure of the research output.
    """
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


# Create a parser that forces the LLM to follow this schema
parser = PydanticOutputParser(pydantic_object=ResearchResponse)


# -------------------------------
# Prompt template
# -------------------------------
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a professional research assistant.
            Research the topic clearly.
            Use web search or wikipedia if needed.
            Return ONLY valid JSON in this format:
            {format_instructions}
            """
        ),
        ("human", "{query}")
    ]
).partial(format_instructions=parser.get_format_instructions())


# -------------------------------
# Take user input
# -------------------------------
query = input("\nWhat can I help you research? : ")


# Format prompt for the LLM
formatted_prompt = prompt.format_messages(query=query)


# Invoke LLM
raw_response = llm.invoke(formatted_prompt)

print("\nRaw LLM Output:\n", raw_response.content)


# -------------------------------
# Try parsing structured output
# -------------------------------
try:
    structured_response = parser.parse(raw_response.content)

    print("\nStructured Research Output:\n", structured_response)

    # Save result to file
    save_tool.run(str(structured_response))

except Exception as e:
    print("\nError parsing response:", e)
    print("Raw Output:\n", raw_response.content)
