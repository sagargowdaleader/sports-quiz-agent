from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

sport = input("Enter sport (Cricket, Football, Tennis, etc.): ")
difficulty = input("Enter difficulty (Easy/Medium/Hard): ")
num_questions = input("How many questions? ")

prompt = f"""
Generate {num_questions} multiple-choice quiz questions about {sport}.

Difficulty: {difficulty}

Return ONLY valid JSON in this format:

[
  {{
    "question": "...",
    "options": ["A", "B", "C", "D"],
    "answer": "...",
    "explanation": "..."
  }}
]
"""

response = client.chat.completions.create(
    model="google/gemini-2.5-flash-lite",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

quiz = response.choices[0].message.content

print("\nGenerated Quiz:\n")
print(quiz)

try:
    data = json.loads(quiz)

    with open("quiz.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\n✅ Quiz saved successfully as quiz.json")

except Exception:
    print("\n⚠️ The AI response was not valid JSON.")
    print("Response:")
    print(quiz)