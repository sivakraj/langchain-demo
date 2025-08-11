from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate

llm = OllamaLLM(model="mistral")

first_prompt = PromptTemplate(
    input_variables=["question", "language"],
    template="""
    You are a developer assistant. 
    You will answer the question based on the provided context.
    Write a code in language: {language} to solve the problem: {question}
    """
)

second_prompt = PromptTemplate(
    input_variables=["code"],
    template="""
    You are a developer assistant. 
    Review the following code and write unit test for the same: {code}
    """
)

first_chain = first_prompt | llm | (lambda code: (print(code), code)[1])
second_chain = second_prompt | llm

final_chain = first_chain | second_chain

question = input("Please enter your question: ")
language = input("Please enter the programming language: ")

response = final_chain.invoke({"question": question, "language": language})

print("Generated Code:", response)
