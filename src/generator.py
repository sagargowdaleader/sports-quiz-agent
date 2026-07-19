from openai import OpenAI
from src.config import OPENAI_API_KEY, BASE_URL, MODEL

client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=BASE_URL,
)

def generate_quiz(sport, difficulty, num_questions):
    prompt = f"""
Generate {num_questions} multiple-choice quiz questions about {sport}.

Difficulty: {difficulty}

Return ONLY valid JSON.

Each question must contain:
- question
- options (4)
- answer
- explanation
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content