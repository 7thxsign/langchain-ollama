# main_prompt.py
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3.1:8b", temperature=0.2)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Answer in at most 3 sentences."),
    ("human", "{question}")
])

chain = prompt | llm  # LCEL composition
out = chain.invoke({"question": "Explain LangChain in simple terms."})
print(out.content)
