from fastapi import APIRouter
from fastapi.responses import JSONResponse
from utils.llm import call_gemini_api

router = APIRouter()

@router.get("/handson/{topic}", tags=["Hands-on"])
async def handson_topic(topic: str):
    prompt = f"""
    Design a simple hands-on activity for '{topic}' that rural youth can complete with common resources. Give step-by-step instructions and a way to check if it worked.

    Your response must be a JSON object with this structure:
    {{
      "topic": "{topic}",
      "project_title": "...",
      "description": "...",
      "materials_needed": ["...", "..."],
      "steps": ["Step 1: ...", "Step 2: ..."],
      "check_if_it_worked": "..."
    }}
    """
    response = call_gemini_api(prompt)
    if isinstance(response, dict) and response.get("error"):
        return JSONResponse(status_code=500, content=response)
    return response