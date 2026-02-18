from agents.llm import get_structured_llm
from agents.tools.file_tools import create_file
from agents.tools.code_tools import trigger_pipeline

def generate_transformer_node(state):
    try:
        structured_llm = get_structured_llm()
        response = structured_llm.invoke(state["user_input"])
        return {
            "structured_output": response.model_dump(),
            "error": None
        }
    except Exception as e:
        return {"error": str(e)}

def create_file_node(state):
    try:
        data = state["structured_output"]
        full_path = f"{data['file_path']}/{data['file_name']}"

        create_file.invoke({
            "file_path": full_path,
            "content": data["file_content"]
        })

        return state
    except Exception as e:
        return {"error": str(e)}

def rebuild_pipeline_node(state):
    try:
        trigger_pipeline.invoke({})
        return state
    except Exception as e:
        return {"error": str(e)}
