"""
This file will be used for Doing Realtime Chatting with your Chatbot application.
"""

import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# Page Config
st.set_page_config(page_title="Simple Langchain ChatBot using Groq", page_icon="*")


# Title and Markdown
st.title("Simple Langchain ChatBot using Groq")
st.markdown("Learning Langchain Basic!")


with st.sidebar:
    st.header("Settings")

    # API Key
    api_key = st.text_input(
        "GROQ API Key",
        type="password",
        help="Get your free API Key from console.groq.com",
    )

    # Model Selection
    model_name = st.selectbox(
        "Model", ["llama-3.1-8b-instant", "gemma2-9b-it"], index=0
    )

    # Clear Button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize the session
if "messages" not in st.session_state:
    st.session_state.messages = []


# Initialize LLM
@st.cache_resource
def get_chain(api_key, model_name):
    if not api_key:
        return None

    # Initialize the GROQ Model
    llm = ChatGroq(
        groq_api_key=api_key, model_name=model_name, temperature=0.7, streaming=True
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistance powered by Groq. Answer question clearly and concisely",
            ),
            ("user", "{question}"),
        ]
    )

    # Create Chain
    chain_response = prompt | llm | StrOutputParser()
    return chain_response


# get chain
chain = get_chain(api_key, model_name)

if not chain:
    st.warning("Please Enter your GROQ API Key to start chatting!")
    st.markdown("[Get your free GROQ API Key here](https://console.groq.com)")

else:
    # Display the Chat Message.
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # chat input
    question = st.chat_input("Ask me anything")
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        # Generate response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                # Stream response from Groq
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "|")

                message_placeholder.markdown(full_response)

                # Add to history
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )

            except Exception as error:
                st.error(f"Error:", {str(error)})


# Example:=
st.markdown("---")
st.markdown("### Try these Example:")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- What is Langchain?")
    st.markdown("- Explain the Groq's LPU technology.")

with col2:
    st.markdown("- How do I learn programming language?")
    st.markdown("- Write a haiku about AI.")

# Footer
st.markdown("---")
st.markdown("Built with Langchain & Groq, to enhance your experience faster!!!")
