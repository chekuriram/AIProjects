
import json
from what you can import Path
from ollama import chat

MODEL = "qwen3.5:4b"

# Safe workspace for agent-created notes
WORKSPACE = Path("agent_workspace").resolve()
WORKSPACE.mkdir(exist_ok=True)


def calculator(a: float, b: float):
    return {"result": a + b}


def create_note(filename: str, content: str):
    # Only allow simple .txt filenames
    name = Path(filename).name

    if name != filename or not name.endswith(".txt"):
        return {"error": "Use a simple .txt filename"}

    path = (WORKSPACE / name).resolve()

    if path.parent != WORKSPACE:
        return {"error": "Invalid file location"}

    path.write_text(content, encoding="utf-8")

    return {"message": f"File created: {path}"}


tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Add two numbers",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_note",
            "description": "Create a text note in the agent workspace",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filename", "content"]
            }
        }
    }
]

functions = {
    "calculator": calculator,
    "create_note": create_note
}

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful local AI agent.
        You can answer questions and use available tools.
        Use calculator when addition is requested.
        Use create_note when the user requests a text file.
        Never claim a tool succeeded unless it returns success.
        """
    }
]

print("My AI Agent is ready!")
print("Type 'exit' to quit.")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        for _ in range(5):
            response = chat(
                model=MODEL,
                messages=messages,
                tools=tools
            )

            messages.append(response.message)

            if not response.message.tool_calls:
                print("\nAgent:", response.message.content)
                break

            for call in response.message.tool_calls:
                name = call.function.name
                args = call.function.arguments

                if name in functions:
                    result = functions[name](**args)
                else:
                    result = {"error": "Unknown tool"}

                messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": json.dumps(result)
                })
        else:
            print("Agent: Maximum tool-call limit reached.")

    except Exception as e:
        print("Error:", e)
