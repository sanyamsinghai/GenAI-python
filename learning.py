# euron_example.py
import os
import sys
import requests

try:
    # Optional: use python-dotenv to load .env automatically
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    # If python-dotenv isn't installed, assume environment vars are already set
    pass

EURON_API_KEY = os.getenv("EURON_API_KEY")
if not EURON_API_KEY:
    sys.exit("Missing EURON_API_KEY. Add it to .env or set the environment variable before running.")

def generate_completion(prompt="Write a poem about artificial intelligence"):
    url = "https://api.euron.one/api/v1/euri/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {EURON_API_KEY}"
    }
    payload = {
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "model": "gpt-4.1-nano",
        "max_tokens": 1000,
        "temperature": 0.7
    }

    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    data = response.json()
    print(data['choices'][0]['message']['content'])

if __name__ == "__main__":
    generate_completion()