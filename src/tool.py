from datetime import datetime
from pathlib import Path

def calculator(expression: str)->str:
    """Safely evaluate a basic math expression like '12 * (3+4)'."""
    allowed = set("0123456789+-*/(). ")
    if not expression or not set(expression) <= allowed:
        return "Error: only numbers and + - * / ( ) are allowed. "
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as e:
        return f"Error: {e}"

def get_current_time() -> str:
    """Return the current local datew and time."""
    return datetime.now().strftime("%A, %d %B %Y, %I:%M %p")

def save_note(text: str)->str:
    """Append a note to data/notes.txt."""
    path = Path(__file__).parent.parent / "data" / "notes.txt"
    path.parent.mkdir(exist_ok=True)
    with open(path, "a", encoding="utf-8" ) as f:
        f.write(text + "\n")
    return "Note saved."

TOOL_SCHEMAS = [
    {
      "type": "function",
      "function": {
        "name": "calculator",
        "description": "Evaluate a math expression exactly. Use this for ANY arithmetic instead of calculating yourself.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "A math expression such as '12 * (3+4)'. Only numbers and + - * / ( ) allowed.",
                }
            },
            "required": ["expression"],
        },
      },
    },
    {
      "type":"function",
      "function":{
        "name": "get_current_time",
        "description": "Get the current local date and time. Use this when the user asks about today,s date or the time.",
        "parameters": {"type": "object", "properties":{}},
      },
    },
    {
      "type":"function",
      "function": {
        "name": "save_note",
        "description": "Save a short note for the user to a file. Use this only when the user asks to save or remember a note.",
        "parameters": {
            "type": "object",
            "properties":{
                "text": {"type": "string", "description": "The note text to save."}
            },
            "required": ["text"],
        },
      },
    },
]

TOOL_REGISTRY = {
    "calculator": calculator,
    "get_current_time": get_current_time,
    "save_note": save_note,
}

if __name__ == "__main__":
    print(calculator("48213 * 7391"))
    print(calculator("__import__('os)"))
    print(get_current_time())
    print(save_note("Phase 3 test note"))
