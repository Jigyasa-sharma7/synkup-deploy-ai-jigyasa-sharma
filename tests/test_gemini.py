
import os
import pytest
from dotenv import load_dotenv
from google import genai

def test_gemini_api_connection():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")
    assert api_key, "Gemini API key not found in .env"

    client = genai.Client(api_key=api_key)

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Reply with the word SUCCESS."
        )

        assert response.text, "Gemini returned an empty response."

    finally:
        client.close()
