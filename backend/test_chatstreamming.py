import requests
from test_llm_call import api_key, models,headers
import json

URL = f"https://generativelanguage.googleapis.com/v1beta/models/{models}:streamGenerateContent?alt=sse"
body = {"contents": [{"parts": [{"text": "Write a short story about a robot."}]}]}
with requests.post(URL, headers=headers, json=body, stream=True, timeout=60) as resp:
    for line in resp.iter_lines():
        if line.startswith(b"data: "):
            chunk = json.loads(line[6:])
            print(chunk["candidates"][0]["content"]["parts"][0]["text"], end="", flush=True)

print()