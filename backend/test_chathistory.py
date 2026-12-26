import requests
from test_llm_call import URL, headers

h=[]
def chat(msg):
    h.append({"role": "user", "parts": [{"text": msg}]})
    body = {"contents": h}
    resp = requests.post(URL, headers=headers, json=body, timeout=60)
    reply = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    h.append({"role": "model", "parts": [{"text": reply}]})
    return reply
while True:
    msg = input("You: ")
    if msg.lower() in ("quit", "exit"):
        break
    print("Gemini:", chat(msg))