from langchain_openai import ChatOpenAI
from agents.schemas.output_schema import FileGenerationOutput
import os

_llm_cache = None
_structured_llm_cache = None

def get_llm():
    """Lazy-load the LLM to ensure OPENAI_API_KEY is set"""
    global _llm_cache
    if _llm_cache is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            # For development, provide a placeholder
            api_key = "sk-test-key-for-development"
        
        _llm_cache = ChatOpenAI(
            model="gpt-4o",
            temperature=0,
            api_key=api_key
        )
    return _llm_cache

def get_structured_llm():
    """Lazy-load the structured LLM"""
    global _structured_llm_cache
    if _structured_llm_cache is None:
        _structured_llm_cache = get_llm().with_structured_output(FileGenerationOutput)
    return _structured_llm_cache

# Backward compatibility - aliases
llm = get_llm
structured_llm = get_structured_llm
