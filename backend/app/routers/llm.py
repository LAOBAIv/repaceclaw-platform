from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

try:
    import litellm
    LITELLM_AVAILABLE = True
except ImportError:
    LITELLM_AVAILABLE = False

router = APIRouter(prefix="/api/llm", tags=["LLM"])

class ModelConfig(BaseModel):
    provider: str
    model: str
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    temperature: float = 0.7
    max_tokens: Optional[int] = None

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    config: ModelConfig
    stream: bool = False

class ChatResponse(BaseModel):
    content: str
    usage: Optional[Dict[str, Any]] = None
    model: str

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not LITELLM_AVAILABLE:
        raise HTTPException(status_code=500, detail="LiteLLM not installed")
    
    try:
        # Convert messages to LiteLLM format
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        # Build model string
        model = f"{request.config.provider}/{request.config.model}"
        
        # Call LiteLLM
        response = litellm.completion(
            model=model,
            messages=messages,
            api_key=request.config.api_key,
            base_url=request.config.base_url,
            temperature=request.config.temperature,
            max_tokens=request.config.max_tokens,
            stream=request.config.stream
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            usage=response.usage,
            model=response.model
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/models")
async def list_models():
    """List available models from LiteLLM"""
    if not LITELLM_AVAILABLE:
        return {"error": "LiteLLM not installed", "models": []}
    
    try:
        # Common model providers
        providers = {
            "openai": ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"],
            "anthropic": ["claude-3-opus-20240229", "claude-3-sonnet-20240229", "claude-3-haiku-20240307"],
            "azure": ["gpt-4", "gpt-35-turbo"],
            "cohere": ["command-r", "command-r-plus"],
            "ollama": ["llama2", "llama3", "mistral"],
        }
        return {"providers": providers}
    except Exception as e:
        return {"error": str(e), "models": []}