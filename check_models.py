import os
import requests
from dotenv import load_dotenv

load_dotenv()

print("\n===== GROQ MODELS =====\n")

try:
    response = requests.get(
        "https://api.groq.com/openai/v1/models",
        headers={
            "Authorization": "Bearer " + os.getenv("GROQ_API_KEY", "")
        },
        timeout=20
    )

    print("Status:", response.status_code)

    if response.ok:
        for model in response.json()["data"]:
            print(model["id"])
    else:
        print("Unable to retrieve Groq models")

except Exception as e:
    print(type(e).__name__)


print("\n===== GEMINI MODELS =====\n")

try:
    response = requests.get(
        "https://generativelanguage.googleapis.com/v1beta/models",
        headers={
            "x-goog-api-key": os.getenv("GEMINI_API_KEY", "")
        },
        timeout=20
    )

    print("Status:", response.status_code)

    if response.ok:
        for model in response.json().get("models", []):
            if "generateContent" in model.get(
                "supportedGenerationMethods", []
            ):
                print(model["name"])
    else:
        print("Unable to retrieve Gemini models")

except Exception as e:
    print(type(e).__name__)