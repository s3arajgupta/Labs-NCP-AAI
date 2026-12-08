import math

TOOL_REGISTRY = {}

def register_tool(name, description, parameters):
    """Decorator to register a tool with its schema."""
    def decorator(func):
        TOOL_REGISTRY[name] = {
            "function": func,
            "schema": {
                "type": "function",
                "function": {
                    "name": name,
                    "description": description,
                    "parameters": parameters,
                },
            },
        }
        return func
    return decorator

@register_tool(
    name="calculator",
    description="Evaluate a mathematical expression. Supports +, -, *, /, sqrt, pow.",
    parameters={
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "A Python math expression, e.g. '2 + 3 * 4' or 'math.sqrt(16)'"
            }
        },
        "required": ["expression"],
    },
)
def calculator(expression: str) -> str:
    """Safely evaluate a math expression."""
    allowed_names = {"math": math, "sqrt": math.sqrt, "pow": pow, "abs": abs}
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

@register_tool(
    name="string_length",
    description="Return the character count of a given string.",
    parameters={
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "The string to measure"}
        },
        "required": ["text"],
    },
)
def string_length(text: str) -> str:
    return str(len(text))