from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, List
from fastapi.responses import JSONResponse
from utils.llm import call_gemini_api

router = APIRouter(prefix="/quiz", tags=["Quiz"])

class QuizQuestionData(BaseModel):
    question_id: str
    text: str
    correct_answer: str

class QuizSubmission(BaseModel):
    answers: Dict[str, str]
    questions: List[QuizQuestionData]

@router.get("/{topic}/start")
async def start_quiz(topic: str):
    prompt = f"""
    Generate a 3-question, beginner-level multiple-choice quiz on '{topic}'. For each question, supply 4 options and the correct answer with a short explanation.

    Your response must be a JSON object with this structure:
    {{
      "topic": "{topic}",
      "questions": [
        {{
          "question_id": "q1",
          "text": "...",
          "options": ["...", "...", "...", "..."],
          "correct_answer": "...",
          "explanation": "..."
        }},
        {{
          "question_id": "q2",
          "text": "...",
          "options": ["...", "...", "...", "..."],
          "correct_answer": "...",
          "explanation": "..."
        }}
      ]
    }}
    """
    response = call_gemini_api(prompt)
    if isinstance(response, dict) and response.get("error"):
        return JSONResponse(status_code=500, content=response)
    return response

@router.post("/{topic}/submit")
async def submit_quiz(topic: str, submission: QuizSubmission):
    prompt = f"""
    Review these quiz answers for '{topic}':
    User Answers: {submission.answers}
    Original Questions with Correct Answers: {submission.questions}

    For each question, tell if it’s correct, provide explanation, and summarize what the user should review.

    Your response must be a JSON object with this structure:
    {{
      "score": "X/Y",
      "feedback": [
        {{
          "question_id": "q1",
          "user_answer": "...",
          "is_correct": true/false,
          "explanation": "..."
        }}
      ],
      "summary": "..."
    }}
    """
    response = call_gemini_api(prompt)
    if isinstance(response, dict) and response.get("error"):
        return JSONResponse(status_code=500, content=response)
    return response

@router.get("/{topic}/results")
async def get_results(topic: str):
    prompt = f"""
    Summarize this user's recent quiz performance on '{topic}'. Highlight strengths, repeated mistakes, and suggest specific resources or lessons.

    Your response must be a JSON object with this structure:
    {{
      "topic": "{topic}",
      "strengths": ["..."],
      "areas_for_improvement": ["..."],
      "suggested_lessons": ["/teach/some_topic", "/handson/another_topic"]
    }}
    """
    response = call_gemini_api(prompt)
    if isinstance(response, dict) and response.get("error"):
        return JSONResponse(status_code=500, content=response)
    return response