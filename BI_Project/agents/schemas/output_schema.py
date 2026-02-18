from pydantic import BaseModel

class FileGenerationOutput(BaseModel):
    file_name: str
    file_path: str
    file_content: str
