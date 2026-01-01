
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# 1. Setup
llm = ChatOllama(model="llama3.1")

# tells the model to act as...
system_prompt = (
    "Act as a professional communications assistant that transforms "
    "rough user drafts into polished, clear, and grammatically perfect "
    "emails while strictly preserving the original intent and tone."
    )
chat_history = [SystemMessage(content=system_prompt)]

# 2. Event Loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit']: break

    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))

    # Get response using full history
    result = llm.invoke(chat_history)
    
    # Add AI response to history
    chat_history.append(AIMessage(content=result.content))
    
    print(f"AI: {result.content}")



