import json
from llm import chat_raw
from tool import TOOL_SCHEMAS, TOOL_REGISTRY

MAX_STEPS = 5
def run_tool(name: str, raw_args: str)-> str:
    """Run one tool safely. Always returns a string, never crashes."""
    if name not in TOOL_REGISTRY:
        return f"Error: unknown tool '{name}."
    try:
        args = json.loads(raw_args or "{}")
        return str(TOOL_REGISTRY[name](**args))
    except Exception as e:
        return f"Error while running {name}: {e}"

        
def run_agent(history: list[dict]) -> str:
    """Take the conversation history, run the tool loop, return the final reply.
    Updates `history` in place."""
    for _ in range(MAX_STEPS):
        message = chat_raw(history, tools= TOOL_SCHEMAS)
        print("DEBUG TOOL_CALLS:", message.tool_calls)

        #Case 1: no tool requested -> this is the final answer
        if not message.tool_calls:
            reply = message.content or ""
            history.append({"role": "assistant", "content": reply})
            return reply

        #Case 2: tools requested-> record the request, run each tool
        history.append({
            "role": "assistant",
            "content": message.content or "",
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments,
                    },
                }
                for call in message.tool_calls
            ],
        })

        for call in message.tool_calls:
            result = run_tool(call.function.name, call.function.arguments)
            print(f" [tool] {call.function.name}({call.function.arguments}) -> {result}")
            history.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content":result,
            })
            #loop again: the model now sees the results
    return "Sorry, I couldn't finish that within the step limit."
    