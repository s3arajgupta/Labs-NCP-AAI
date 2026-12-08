# import nat
# import math
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # Register tool implementations that match the YAML function names
# @nat.function("calculator")
# def calculator(expression: str) -> str:
#     allowed_names = {"math": math, "sqrt": math.sqrt, "pow": pow, "abs": abs}
#     try:
#         result = eval(expression, {"__builtins__": {}}, allowed_names)
#         return str(result)
#     except Exception as e:
#         return f"Error: {e}"

# @nat.function("string_length")
# def string_length(text: str) -> str:
#     return str(len(text))

# # Load agent from YAML
# agent = nat.from_yaml("nat_agent.yaml")

# if __name__ == "__main__":
#     test_queries = [
#         "What is the square root of 144 plus 13?",
#         "How many characters are in the word 'supercalifragilisticexpialidocious'?",
#         "What is 2^10 divided by the length of the string 'hello world'?",
#     ]
#     for q in test_queries:
#         print(f"\n{'='*60}")
#         print(f"QUERY: {q}")
#         response = agent.run(q)
#         print(f"ANSWER: {response}")

import asyncio
import math
from dotenv import load_dotenv

from nat.builder.builder import Builder
from nat.builder.function_info import FunctionInfo
from nat.cli.register_workflow import register_function
from nat.data_models.function import FunctionBaseConfig
from nat.runtime.loader import load_workflow

load_dotenv()


# 1. Define config classes whose `name` matches `_type` in nat_agent.yaml
class CalculatorConfig(FunctionBaseConfig, name="calculator"):
    pass


class StringLengthConfig(FunctionBaseConfig, name="string_length"):
    pass


# 2. Register tool implementations
@register_function(config_type=CalculatorConfig)
async def calculator_fn(config: CalculatorConfig, builder: Builder):
    async def _calculator(expression: str) -> str:
        """Evaluate a safe mathematical expression (supports math, sqrt, pow, abs)."""
        allowed_names = {"math": math, "sqrt": math.sqrt, "pow": pow, "abs": abs}
        try:
            # Replace ^ with ** in case the LLM passes caret exponentiation
            expr = expression.replace("^", "**")
            result = eval(expr, {"__builtins__": {}}, allowed_names)
            return str(result)
        except Exception as e:
            return f"Error: {e}"

    yield FunctionInfo.from_fn(
        _calculator,
        description="Evaluate a mathematical expression. Supports +, -, *, /, **, sqrt(), pow(), abs().",
    )


@register_function(config_type=StringLengthConfig)
async def string_length_fn(config: StringLengthConfig, builder: Builder):
    async def _string_length(text: str) -> str:
        """Return the exact character length of a string."""
        return str(len(text))

    yield FunctionInfo.from_fn(
        _string_length,
        description="Return the number of characters in the given text string.",
    )


# 3. Load and run the workflow asynchronously
async def main():
    test_queries = [
        "What is the square root of 144 plus 13?",
        "How many characters are in the word 'supercalifragilisticexpialidocious'?",
        "What is 2^10 divided by the length of the string 'hello world'?",
    ]

    async with load_workflow("nat_agent.yaml") as workflow:
        for q in test_queries:
            print(f"\n{'='*60}")
            print(f"QUERY: {q}")
            async with workflow.run(q) as runner:
                response = await runner.result(to_type=str)
                print(f"ANSWER: {response}")


if __name__ == "__main__":
    asyncio.run(main())