import time, random, requests
from test_llm_call import URL, headers

def post_with_retry(url, headers, body, max_tries=5):
    for attempt in range(max_tries):
        try:
            resp = requests.post(url, headers=headers, json=body, timeout=60)
        except requests.exceptions.RequestException:
            resp = None
        if resp is not None and resp.status_code not in (429, 500, 503):
            resp.raise_for_status()
            return resp.json()
        wait = 2 ** attempt + random.random()
        print(f"Attempt {attempt + 1} failed, retrying in {wait:.1f}s")
        time.sleep(wait)
    raise RuntimeError("Gave up after retries")

if __name__ == "__main__":
    body = {"contents": [{"parts": [{"text": "Explain a hash map in 2 lines."}]}]}
    data = post_with_retry(URL, headers, body)
    print(data["candidates"][0]["content"]["parts"][0]["text"])