import streamlit as st
from models.llm import generate_response
from utils.rag_utils import process_document, retrieve_context
from utils.web_search import search_web

# Page config
st.set_page_config(page_title="Career Assistant", page_icon="🎯")

# Title
st.title("🎯 Smart Career Assistant Chatbot")

# Upload resume
uploaded_file = st.file_uploader("📄 Upload your Resume (PDF)", type="pdf")

# Store vector DB
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

# Process resume
if uploaded_file:
    st.session_state.vector_store = process_document(uploaded_file)
    st.success("✅ Resume processed successfully!")

# Mode selection
mode = st.radio("🧠 Response Mode", ["concise", "detailed"])

# User input
query = st.text_input("💬 Ask your career-related question:")

# Chat logic
if query:
    context = ""

    # Step 1: Try RAG (resume)
    if st.session_state.vector_store:
        context = retrieve_context(st.session_state.vector_store, query)

    # Step 2: If no context → Web search
    if not context or context.strip() == "":
        context = search_web(query)

    # Final prompt
    final_prompt = f"""
You are an intelligent career assistant.

Use the context below to answer the question.

Context:
{context}

Question:
{query}
"""

    # Get response
    response = generate_response(final_prompt, mode)

    # Display
    st.markdown("### 🤖 Response:")
    st.write(response)