from fastapi import FastAPI
from tools import teach, handson, quiz

app = FastAPI(
    title="EduReach MCP Server",
    description="An AI-powered platform for rural youth skill-building.",
    version="1.0.0"
)

app.include_router(teach.router)
app.include_router(handson.router)
app.include_router(quiz.router)

@app.get("/", tags=["Root"])
async def read_root():
    return {
        "message": "Welcome to the EduReach MCP API!",
        "hackathon": "Puch AI Hackathon",
        "goal": "Deliver personalized, hands-on skill-building for rural youth."
    }