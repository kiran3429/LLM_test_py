import json
import requests
from test_llm_call import URL, headers

body = {
    "contents": [{"parts": [{"text": "Give me 3 beginner DSA topics with a difficulty from 1 to 5."}]}],
    "generationConfig": {
        "temperature": 0,
        "responseMimeType": "application/json",
        "responseSchema": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "topic": {"type": "STRING"},
                    "difficulty": {"type": "INTEGER"}
                },
                "required": ["topic", "difficulty"]
            }
        }
    }
}

resp = requests.post(URL, headers=headers, json=body, timeout=60)
text = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
topics = json.loads(text)

for t in topics:
    print(t["topic"], "→", t["difficulty"])