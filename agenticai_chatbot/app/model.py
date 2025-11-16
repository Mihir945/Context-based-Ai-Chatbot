# from pydantic import BaseModel
# from typing import List

# class RequestState(BaseModel):
#     model_name:str
#     model_provider:str
#     system_prompt:str
#     messages:List[str]
#     allow_search:bool



#-----------------------
from pydantic import BaseModel
from typing import List, Optional

class ChatMessage(BaseModel):
    role: str
    content: str

class RequestState(BaseModel):
    model_name: str
    messages: List[ChatMessage]
    allow_search: bool = False
    system_prompt: str
    model_provider: str
    session_id: Optional[str] = None
