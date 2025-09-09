🚀 Agent AI using MCP (Model Context Protocol)

This project is an Agent AI application built using MCP (Model Context Protocol).
It was inspired by a tutorial from Krish Naik
 — his explanation and breakdown of the process made the concepts of agent workflows and MCP integration very easy to understand.

------------------------------------
 📌 Features

✅ Implements an Agent AI using MCP

✅ Demonstrates how agents can interact with context and tools dynamically

✅ Follows best practices for secret management (.env for API keys)

✅ Clean codebase with Git & GitHub workflow


--------------------------
⚙️ Installation & Setup
--------------------------
1. Clone the repository
git clone https://github.com/rjarupula1729/mcp_agent1.git
cd mcp_agent1

2. Create a virtual environment (recommended)
uv venv #if not installed UV then try to install using PIP INSTALL UV
# Activate it
.venv\Scripts\activate   # Windows
source venv/bin/activate # Linux / macOS

3. Install dependencies
pip install -r pyproject.toml


(or use uv sync if you’re managing with uv)

4. Set up your environment variables
Create a .env file in the project root:

GORQ_KEY="your_api_key_here" # To get GROQ_KEY please login to the gorq portal and create API KEY and copy it from there, It will appear at the time of creation only. So please careful while copying the KEY.

⚠️ .env is already in .gitignore so your secrets stay safe.

▶️ Running the Project
python app.py


OR (if using uv runner):

uv run app.py
