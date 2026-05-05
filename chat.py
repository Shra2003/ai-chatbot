import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_response(messages: list, temperature: float = 0.7) -> str:   #temp controls creativity.
    """Send full message history to Groq, return reply text."""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",   
        # state-of-the-art open-weights model that performs similarly to GPT-4 but runs incredibly fast on Groq's LPUs.
        messages=messages,
        temperature=temperature,
        max_tokens=600
    )
    return response.choices[0].message.content


def count_tokens(messages: list) -> int:
    """Rough token estimate: 1 token ≈ 4 characters."""
    total_chars = sum(len(m["content"]) for m in messages)
    return total_chars // 4