import requests
from config import GEMINI_API, GEMINI_MODEL


def ask(prompt, system_instruction=""):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    headers = {
        "x-goog-api-key": GEMINI_API,
        "Content-Type": "application/json",
    }

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    if system_instruction:
        payload["system_instruction"] = {
            "parts": [{"text": system_instruction}]
        }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=(10, 90))
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return "Something went wrong, no reply found."


if __name__ == "__main__":
    reply = ask(
        "What is programming?",
        "Reply in 2 short lines using simple English.",
    )
    print(reply)
