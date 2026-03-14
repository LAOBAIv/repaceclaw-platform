"""
火山云智能体 API 服务
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import os

from agent import XHSOperatorAgent, VolcEngineAgent

app = FastAPI(title="小红书运营助手智能体", version="1.0.0")

# 初始化智能体
agent = XHSOperatorAgent()


# 请求模型
class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = "ark-code-latest"


class CaptionRequest(BaseModel):
    topic: str
    style: Optional[str] = "种草"


class ReplyRequest(BaseModel):
    comment: str
    tone: Optional[str] = "友好"


class TagsRequest(BaseModel):
    content: str


class AnalyzeRequest(BaseModel):
    data: str


# API 路由
@app.get("/")
def root():
    return {"name": "小红书运营助手智能体", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    """通用对话"""
    try:
        response = agent.chat(request.message, agent.system_prompt)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/caption")
def generate_caption(request: CaptionRequest):
    """生成笔记文案"""
    try:
        response = agent.generate_caption(request.topic, request.style)
        return {"caption": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/reply")
def generate_reply(request: ReplyRequest):
    """生成评论回复"""
    try:
        response = agent.generate_reply(request.comment, request.tone)
        return {"reply": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tags")
def suggest_tags(request: TagsRequest):
    """推荐标签"""
    try:
        response = agent.suggest_tags(request.content)
        return {"tags": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze")
def analyze_notes(request: AnalyzeRequest):
    """分析笔记数据"""
    try:
        response = agent.analyze_notes(request.data)
        return {"analysis": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
