# 🛍️ Retail Insights AI: Text-to-SQL Assistant

An intelligent, natural language interface for retail databases. This application allows users to query complex sales, product, and customer data using plain English, entirely bypassing the need to write manual SQL.

## Tech Stack
* **Frontend:** Streamlit
* **Agent Framework:** LangChain (SQL Agent Toolkit)
* **LLM:** Llama 3.3 70B (via Groq API for ultra-fast inference)
* **Database:** MySQL / SQLite

## How It Works
The application connects to a relational database and extracts the schema. When a user asks a question, the LangChain agent evaluates the schema, constructs a syntactically correct SQL query, executes it against the database, and translates the returned data back into a natural language response.

## How to Run Locally
1. Clone the repository: `git clone https://github.com/YourUsername/your-repo-name.git`
2. Create a virtual environment: `python -m venv .venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file in the root directory and add your credentials:
   ```text
   GROQ_API_KEY=your_api_key_here
   DATABASE_URL=sqlite:///retail.db  # Or your MySQL connection string