from fastapi import APIRouter
from fastapi.responses import JSONResponse
from utils.llm import call_gemini_api

router = APIRouter()

@router.get("/teach/{topic}", tags=["Teach"])
async def teach_topic(topic: str):
    prompt = f"""
    Explain '{topic}' in simple terms for a rural youth. Use clear, everyday examples, avoid jargon, and give 2-3 practical steps the learner can try immediately.

    Your response must be a JSON object with this structure:
    {{
      "topic": "{topic}",
      "lesson": "...",
      "analogies": ["...", "..."],
      "next_steps": ["...", "..."]
    }}
    """
    response = call_gemini_api(prompt)
    if isinstance(response, dict) and response.get("error"):
        return JSONResponse(status_code=500, content=response)
    return response