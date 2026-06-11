import streamlit as st
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Retail Insights AI",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ Retail Insights AI Assistant")
st.markdown("""
Ask any question about your retail database in plain English! 
The AI will convert your request into SQL, query the database, and return the answer.
""")

# Initialize database connection function
def init_db():
    db_uri = os.getenv("DATABASE_URL")
    if not db_uri:
        st.error("❌ DATABASE_URL is missing from your .env file!")
        st.stop()
    return SQLDatabase.from_uri(db_uri)

# --- FIX: Define db clearly at the top level ---
db = None

try:
    db = init_db()
    st.sidebar.success("⚡ Connected to Database")
    
    with st.sidebar.expander("📊 Database Schema Info"):
        st.code(db.get_table_info())
except Exception as e:
    st.sidebar.error("❌ Database Connection Failed")
    st.error(f"Please check your database credentials in the .env file: {e}")
    st.stop()  # Stops the app right here if the database isn't working

# Initialize LLM (Using Groq Free Tier)
# Initialize LLM (Using Groq Free Tier)
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

# 1. Wrap your database and LLM inside the new SQL Toolkit
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# 2. Pass the toolkit to the agent instead of the raw 'db'
agent_executor = create_sql_agent(
    llm=llm, 
    toolkit=toolkit, 
    verbose=True, 
    agent_type="tool-calling"
)
# ... (rest of your chat history and input code stays exactly the same)

# Initialize chat history in session state if it doesn't exist
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sql" in message:
            with st.expander("🛠️ View Generated SQL"):
                st.code(message["sql"], language="sql")

# React to user input
if user_query := st.chat_input("e.g., What are the top 5 most expensive products?"):
    
    # Display user message in chat message container
    st.chat_message("user").markdown(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Generate response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        status_placeholder = st.status("Thinking and querying database...")
        
        try:
            # Run the agent to get the result
            # LangChain's SQL agent handles fetching table info, writing SQL, and executing it
            result = agent_executor.invoke({"input": user_query})
            output_text = result.get("output", "I couldn't fetch an answer.")
            
            status_placeholder.update(label="Database Query Complete!", state="complete")
            response_placeholder.markdown(output_text)
            
            # Store message in history
            st.session_state.messages.append({
                "role": "assistant", 
                "content": output_text
            })
            
        except Exception as e:
            status_placeholder.update(label="Error Executing Query", state="error")
            st.error(f"An error occurred: {e}")