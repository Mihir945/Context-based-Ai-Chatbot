
from fastapi import APIRouter
from app.model import RequestState
from agent.ai_agents import get_response_from_ai_agent

router = APIRouter()
ALLOWED_MODEL_NAMES = ["llama-3.1-8b-instant", "gemini-1.5-pro"]

@router.post("/chat")
def chat_endpoint(request: RequestState):
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name"}
    
    try:
        response = get_response_from_ai_agent(
            llm_id=request.model_name,
            messages=request.messages,
            allow_search=request.allow_search,
            system_prompt=request.system_prompt,
            provider=request.model_provider,
            session_id=request.session_id or "default"
        )
        return {"message": response}
    except Exception as e:
        return {"error": str(e)}
