import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key=os.environ["GEMINI_API_KEY"]
models=os.environ["MODEL"]
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{models}:generateContent"
print("Key loaded:", api_key is not None, "| length:", len(api_key))
headers = {"x-goog-api-key": api_key, "Content-Type": "application/json"}
if __name__=="__main__":
    body = {"contents": [{"parts": [{"text": "Explain a hash map in 2 lines."}]}]}
    resp = requests.post(URL, headers=headers, json=body, timeout=60)
    print(resp.status_code)
    data = resp.json()
    print(data["candidates"][0]["content"]["parts"][0]["text"])
    print(data["usageMetadata"]["totalTokenCount"])

