# Auto_research_bot
An AI-powered research assistant built with LLaMA 3 and LangChain that automatically plans steps, selects tools, searches the web/Wikipedia, and saves structured results to a text file.

This project is an AI-powered research assistant built using LLaMA 3 (Ollama) and LangChain.
It automatically:

1. plans research steps
2. selects tools intelligently
3. performs web search and Wikipedia lookup
4. generates clean structured output
5. saves results into a text file with timestamps

🚀 Features

1. 🔍 Automatic tool selection (web search / Wikipedia)
2. 🧠 Uses local LLaMA 3 via Ollama
3. 📦 Structured JSON output using Pydantic
4. 📝 Saves result to research_output.txt
5. 🖥️ Simple command-line interface
6. 🛠️ Clean modular code (main.py + tools.py)

🛑 Requirements

1. Python 3.10+
2. Ollama installed
3. LLaMA 3 model pulled in Ollama
4. Internet access (for search tools)

📦 Installation
git clone <your-repo-link>
cd <project-folder>
pip install -r requirements.txt

🧠 Model Setup (Ollama)

Make sure Ollama is installed, then run:

ollama pull llama3

▶️ How to Run

Run:

python main.py


Then type any research topic in the terminal.

Example:

What can I help you research? : Quantum computing applications


Output is:

1. shown in console
2. also saved to research_output.txt

📂 Project Structure
├── main.py        # Core AI pipeline
├── tools.py       # Search, Wikipedia, save-to-file tools
└── research_output.txt (auto-created)

🛠️ Tech Stack

1. Python
2. LangChain
3. Ollama (LLaMA 3)
4. DuckDuckGo Search
5. Wikipedia API
6. Pydantic

✨ Future Improvements

1. GUI version
2. Multi-agent collaboration
3. PDF export
4. Support for more tools
5. Error-resilient JSON repair
