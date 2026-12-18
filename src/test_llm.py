from openai import OpenAI, APIStatusError, APIConnectionError
from llm import chat

try:
    print(chat([{"role":"user" , "content": "Say hello in  5 words"}]))
except APIConnectionError:
    print("Can't reach the server. Is Ollama running?")
except APIStatusError as e:
    print("STATUS:", e.status_code)
    print("BODY:", e.response.text)