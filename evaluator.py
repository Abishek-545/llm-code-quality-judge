import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def clean_json_response(text):
    return text.strip().replace("```json", "").replace("```", "").strip()


def evaluate_code(problem, reference_code, ai_code):
    prompt = f"""
You are a senior software engineer reviewing AI-generated code changes.

Compare the AI-generated code against the developer-approved reference implementation.

Problem:
{problem}

Developer-approved reference implementation:
{reference_code}

AI-generated implementation:
{ai_code}

Evaluate using this rubric:
1. Functional correctness compared to reference implementation
2. Readability
3. Maintainability
4. Edge-case handling
5. Behavior match with reference implementation

Scores:
- correctness: 1 to 5
- readability: 1 to 5
- maintainability: 1 to 5
- edge_cases: 1 to 5
- behavior_match: 0 to 100 percentage
- overall_score: 1 to 5

Return ONLY valid JSON in this exact format:
{{
  "correctness": 0,
  "readability": 0,
  "maintainability": 0,
  "edge_cases": 0,
  "behavior_match": 0,
  "overall_score": 0,
  "recommendation": "accept/review/reject",
  "feedback": "short explanation"
}}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        text = clean_json_response(response.text)
        return json.loads(text)

    except Exception as e:
        return {
            "correctness": 0,
            "readability": 0,
            "maintainability": 0,
            "edge_cases": 0,
            "behavior_match": 0,
            "overall_score": 0,
            "recommendation": "error",
            "feedback": f"Error: {str(e)}"
        }