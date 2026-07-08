import streamlit as st
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Gemini API Key
os.environ["GOOGLE_API_KEY"] = "GOOGLE_API_KEY"

# LangSmith (Optional)
os.environ["LANGSMITH_TRACING_V2"] = "true"
os.environ["LANGSMITH_API_KEY"] = "LANGSMITH_API_KEY"

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "I am a chatbot. I am here to assist you. Please type your queries."),
        ("user", "Question: {question}")
    ]
)

# Streamlit UI
st.title("LLM-GEMINI PROJECT - BY NIKHIL PADAMTINTIWAR")
input_text = st.text_input("How may I help you?")

# Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2,
    google_api_key=os.environ["GOOGLE_API_KEY"]
)

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)