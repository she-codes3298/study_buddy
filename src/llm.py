import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY", "ollama"),
    #base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
)

#MODEL="gemini-2.5-flash"
MODEL=os.getenv("LLM_API_KEY", "llama3.1")
SYSTEM_PROMPT = """You are Study Buddy, A patientbtutor. Keep answer concise.
You have tools. Follow these rules:
-For ANY arithmetic, use the calculator tool. Never calculate yourself.
-For the current date or time , use the get_current_time tool.
-To save a note, use the save_note tool. Only ay a note was saved after the tool confirms it.
-If no tool is needed, just answer normally."""


def chat(messages:list[dict])->str:
    """Send the full conversation history, return the reply text."""
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role":"system" , "content": SYSTEM_PROMPT}, *messages],
    )
    return response.choices[0].message.content

def chat_raw(message: list[dict], tools: list[dict] | None = None):
    """Like chat(), but returns the full message object(it may contain tool_calls)."""
    kwargs = {}
    if tools:
        kwargs["tools"]=tools
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}, *message],
        **kwargs,
    )
    return response.choices[0].message