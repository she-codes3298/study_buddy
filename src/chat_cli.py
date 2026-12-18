from llm import chat
from agent import run_agent

history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in {"quit", "exit"}:
        break
    history.append({"role": "user", "content": user_input})
    reply= run_agent(history)
    print(f"Buddy: {reply}\n")

    
     