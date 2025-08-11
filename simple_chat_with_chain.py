from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate

llm = OllamaLLM(model="mistral")

prompt = PromptTemplate(
    input_variables=["question"],
    template="""
    You are a helpful assistant.
    You will answer the question based on the provided context.
    Answer the question: {question}
    """
)

chain = prompt | llm

question = input("Please enter your question: ")

response = chain.invoke({"question": question})

print(response)
