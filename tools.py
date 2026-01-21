from langchain.tool import tool
from typing import Optional


def calculator(expression: str) -> str:
    """
    Evaluate a mathematical expression.

    Args:
        expression: A mathematical expression to evaluate (e.g., "2 + 2", "10 * 5")

    Returns:
        The result of the calculation
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return f"REsult: {result}"

    except Exception as e:
        return f"Error evaluating expression: {expression}. Error: {e}"
