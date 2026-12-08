import httpx
import json
import os
from dotenv import load_dotenv
from tools import TOOL_REGISTRY

load_dotenv()

API_KEY = os.environ["NVIDIA_API_KEY"]
BASE_URL = "https://integrate.api.nvidia.com/v1"
MODEL = os.environ["CHAT_MODEL"]
MAX_TURNS = 10

def call_nim(messages: list, tools: list) -> dict:
    """Send a chat completion request with tool definitions."""
    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": MODEL,
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto",
            "max_tokens": 1024,
        },
        timeout=60.0,
    )
    response.raise_for_status()
    return response.json()

def dispatch_tool(name: str, arguments: dict) -> str:
    """Look up a tool by name and call it."""
    if name not in TOOL_REGISTRY:
        return f"Error: unknown tool '{name}'"
    func = TOOL_REGISTRY[name]["function"]
    try:
        return func(**arguments)
    except TypeError as e:
        return f"Error calling {name}: {e}"

def agent_loop(user_query: str) -> str:
    """Run the Perceive -> Reason -> Act -> Observe loop."""
    tools = [entry["schema"] for entry in TOOL_REGISTRY.values()]
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use the provided tools when needed. Always show your reasoning."},
        {"role": "user", "content": user_query},
    ]

    for turn in range(MAX_TURNS):
        print(f"\n--- Turn {turn + 1} ---")

        # REASON: call the LLM
        result = call_nim(messages, tools)
        choice = result["choices"][0]
        message = choice["message"]

        # Check for finish
        if choice["finish_reason"] == "stop":
            final = message.get("content", "")
            print(f"FINAL ANSWER: {final}")
            return final

        # ACT: if the model requested tool calls, execute them
        if "tool_calls" in message and message["tool_calls"]:
            messages.append(message)  # append assistant message with tool_calls
            for tool_call in message["tool_calls"]:
                fn_name = tool_call["function"]["name"]
                fn_args = json.loads(tool_call["function"]["arguments"])
                print(f"  TOOL CALL: {fn_name}({fn_args})")

                # OBSERVE: get the tool result
                observation = dispatch_tool(fn_name, fn_args)
                print(f"  OBSERVATION: {observation}")

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "content": observation,
                })
        else:
            # Model returned content without tool calls — treat as final answer
            final = message.get("content", "")
            print(f"FINAL ANSWER: {final}")
            return final

    return "Error: agent exceeded maximum turns."

if __name__ == "__main__":
    test_queries = [
        "What is the square root of 144 plus 13?",
        "How many characters are in the word 'supercalifragilisticexpialidocious'?",
        "What is 2^10 divided by the length of the string 'hello world'?",
    ]
    for q in test_queries:
        print(f"\n{'='*60}")
        print(f"QUERY: {q}")
        answer = agent_loop(q)
        print(f"ANSWER: {answer}")