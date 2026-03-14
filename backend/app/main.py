from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import llm

app = FastAPI(
    title="Custom Agent Platform API",
    description="A platform for creating and managing custom AI agents",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(llm.router)

@app.get("/")
async def root():
    return {"message": "Hello World", "status": "API is running"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "custom-agent-platform"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)