import json
from llm import client, MODEL, SYSTEM_PROMPT
from tool import TOOL_SCHEMAS, TOOL_REGISTRY

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},

    {"role": "user", "content": "What is 48213 * 7391"},
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    tools=TOOL_SCHEMAS,
)

message = response.choices[0].message

if message.tool_calls:
    messages.append(message)

    for call in message.tool_calls:
        name = call.function.name
        args = json.loads(call.function.arguments)
        print(f"Model wants: {name}({args})")

        result = TOOL_REGISTRY[name](**args)
        print(f"Tool result: {result}")

        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": result,
        })
    final = client.chat.completions.create(
        model=MODEL, messages=messages, tools=TOOL_SCHEMAS
    )
    print("\nFinal answer:", final.choices[0].message.content)
else:
    print("No tool needed:", message.content)
        
# print("content: ", message.content)
# print("tool_calls:", message.tool_calls)
# print()
# print(response.model_dump_json(indent=2))