from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="mistral")

question = "What is the capital of France?"

reponse = llm.invoke(question)

print(reponse)
