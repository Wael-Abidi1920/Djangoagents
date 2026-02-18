from langchain.tools import tool
import os

@tool
def create_file(file_path: str, content: str):
    """
    Create a new file safely.
    """
    if ".." in file_path:
        raise ValueError("Invalid file path")

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    return f"File created at {file_path}"
