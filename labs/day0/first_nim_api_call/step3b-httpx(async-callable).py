import os
import time
import httpx

API_KEY = os.environ["NVIDIA_API_KEY"]
CHAT_MODEL = os.environ["CHAT_MODEL"]
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

payload = {
    "model": f"{CHAT_MODEL}",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant. Be concise."},
        {"role": "user", "content": "What is NVIDIA NIM in two sentences?"},
    ],
    "max_tokens": 100,
    "temperature": 0.7,
}

start = time.time()
response = httpx.post(URL, headers=headers, json=payload, timeout=30.0)
elapsed = time.time() - start

response.raise_for_status()
data = response.json()

print(f"Response: {data['choices'][0]['message']['content']}")
print(f"Latency: {elapsed:.2f}s")
