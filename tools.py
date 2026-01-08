"""
File Name: tools.py

Purpose:
This file defines external helper tools for the AI research assistant:
1. Web search using DuckDuckGo
2. Wikipedia lookup
3. Save research output to a text file
"""

# DuckDuckGo search tool
from langchain_community.tools import DuckDuckGoSearchRun

# Wikipedia tool utilities
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

# Tool wrapper
from langchain_core.tools import Tool

# Used to add timestamps
from datetime import datetime


# -------------------------------
# Save to text file tool
# -------------------------------
def save_to_text(data: str, filename: str = "research_output.txt"):
    """
    Saves research output to a text file with timestamp.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    formatted_text = (
        f"\n--- Research Output ---\n"
        f"Timestamp: {timestamp}\n\n"
        f"{data}\n\n"
    )

    # Append output to file
    with open(filename, "a", encoding="utf-8") as file:
        file.write(formatted_text)

    return f"Data successfully saved to {filename}"


# Register save tool
save_tool = Tool(
    name="save_text_to_file",
    func=save_to_text,
    description="Saves structured research output to a text file"
)


# -------------------------------
# Web search tool
# -------------------------------
search = DuckDuckGoSearchRun()

search_tool = Tool(
    name="web_search",
    func=search.run,
    description="Search the web for relevant information"
)


# -------------------------------
# Wikipedia tool
# -------------------------------
wiki_api = WikipediaAPIWrapper(
    top_k_results=1,
    doc_content_chars_max=1000
)

wiki_tool = WikipediaQueryRun(api_wrapper=wiki_api)
