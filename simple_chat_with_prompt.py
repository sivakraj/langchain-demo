from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate

llm = OllamaLLM(model="mistral")

prompt = PromptTemplate(
    input_variables=["question"],
    template="""
    You are a helpful assistant which is expert on Phone technology.
    You will answer the question based on the provided context.
    Answer the question: {question}
    """
)

question = input("Please enter your question: ")

formatted_prompt = prompt.format(question=question)

print(formatted_prompt)
