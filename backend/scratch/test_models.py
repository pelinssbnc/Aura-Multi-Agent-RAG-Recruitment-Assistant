import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load environment
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api_key)

models_to_test = [
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.0-flash-lite",
]

for model in models_to_test:
    print(f"\nTesting model: {model}...")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Hello, reply with only the word: SUCCESS"
        )
        print(f"Result for {model}: {response.text.strip()}")
    except errors.APIError as e:
        print(f"APIError for {model}: {e}")
    except Exception as e:
        print(f"Unexpected error for {model}: {e}")
