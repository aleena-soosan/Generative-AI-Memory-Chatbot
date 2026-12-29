import json
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_important_memories(user_message):
    """
    Extract important long-term user information.
    """

    prompt = """
You are a personal memory extraction assistant.

Extract only important, explicitly stated facts about the user
that may be useful in future conversations.

Save information such as:
- Name
- Interests
- Learning goals
- Preferences
- Occupation or education
- Long-term projects

Rules:
1. Do not invent information.
2. Do not store ordinary questions or greetings.
3. Do not store temporary information.
4. Do not infer personal facts.
5. Return only a valid JSON array of strings.
6. If no important facts exist, return [].

Examples:

Input: My name is Aleena.
Output: ["The user's name is Aleena."]

Input: I'm learning Python and Data Science.
Output: ["The user is learning Python and Data Science."]

Input: What is machine learning?
Output: []

Input: Hello!
Output: []
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=0,
            max_completion_tokens=300
        )

        result = response.choices[0].message.content

        memories = json.loads(result)

        if not isinstance(memories, list):
            return []

        return [
            memory.strip()
            for memory in memories
            if isinstance(memory, str) and memory.strip()
        ]

    except (json.JSONDecodeError, TypeError, KeyError) as e:
        print("Memory extraction format error:", e)
        return []

    except Exception as e:
        print("Memory extraction API error:", e)
        return []
