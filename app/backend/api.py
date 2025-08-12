from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from app.core.ai_agent import get_response_from_ai_agents
from app.common.logger import get_logger
from app.common.custom_exception import CustomException
from app.config.config_settings import ConfigSettings
from app.common.custom_exception import CustomException
logger = get_logger(__name__)

app = FastAPI(title="Multi AI Agnet Search")

class RequestState(BaseModel):
    model_name:str
    system_prompt:str
    allow_search:bool
    messages:List[str]


@app.post("/chat")
def chat_endpoint(requeststate:RequestState):
    logger.info(f"Recived request for model:{requeststate.model_name}")
    config = ConfigSettings()
    if requeststate.model_name not in config.ALLOWED_MODELS:
        logger.warning(f"requested model is not avilable : {requeststate.model_name}")
        raise HTTPException(status_code=400, detail="Invlaid model si selected")
    
    try:
        response = get_response_from_ai_agents(requeststate.model_name,requeststate.messages,requeststate.system_prompt,requeststate.allow_search)
        return {"response":response}
    except Exception as e:
        logger.error("error during response generation")
        raise HTTPException(
            status_code=500,
            detail=CustomException("Failed to get response from agent", error_detail=e)
            )
    