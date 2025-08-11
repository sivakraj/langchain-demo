from langchain_ollama import OllamaLLM
import streamlit as st

llm = OllamaLLM(model="mistral")

st.title("Simple Chat with Ollama")
question = st.text_input("Ask a question:")

reponse = llm.invoke(question)

if question:
    st.write(reponse)

print(reponse)
