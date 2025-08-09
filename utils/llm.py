import os
import json
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def call_gemini_api(prompt: str):
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        full_prompt = f"{prompt}\n\nImportant: Format your entire response as a single, valid JSON object. Do not include any text, code block markers, or explanations outside of the JSON structure."
        
        response = model.generate_content(full_prompt)
        
        print(f"Raw Gemini response: {response.text}")  # Debug log
        
        # Clean the response to remove markdown code block if present
        cleaned_response = response.text.strip()
        if cleaned_response.startswith('```json'):
            cleaned_response = cleaned_response[len('```json'):].strip()
            if cleaned_response.endswith('```'):
                cleaned_response = cleaned_response[:-len('```')].strip()
        
        return json.loads(cleaned_response)
        
    except Exception as e:
        print(f"API Call Error: {e}")
        return {"error": f"Failed to get a valid response from the AI model: {e}"}