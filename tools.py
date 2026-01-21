from langchain.tool import tool
from typing import Optional


@tool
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


@tool
def note_taker(note: str, filename: str = "notes.txt") -> str:
    """
    save a note to a file

    Args:
        mote: the content to save
        filename: the filename to save to (defaut: note.txt)
        Returns:
        confirmation message

    """

    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{note} \n")

        return f"Note saved to {filename}"

    except Exception as e:
        return f"Error saving note: {str(e)}"


@tool
def note_reader(filename: str = "notes.txt") -> str:
    """
    Read notes from a file
    Args:
        filename: The Filename to read from (default: notes.txt)

    Return:
        The Content of the file
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()

        return content if content else "No notes found."
    except FileNotFoundError:
        return f"File{filename} not fund"
    except Exception as e:
        return f"Error reading notes: {str(e)}"
