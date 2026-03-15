import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are an SEO expert.
Classify the user's keyword into ONE intent only:

- Informational
- Navigational
- Commercial
- Transactional

Respond strictly in JSON format:
{
  "intent": "<intent>",
  "reason": "<short explanation>"
}
"""

def analyze_intent_openai(keyword: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": keyword}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
