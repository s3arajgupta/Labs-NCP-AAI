import os
import time
import json
import requests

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
    "max_tokens": 512,
    "temperature": 0.9,
}

start = time.time()
response = requests.post(URL, headers=headers, json=payload)
elapsed = time.time() - start

response.raise_for_status()
data = response.json()

# Extract key fields
message = data["choices"][0]["message"]["content"]
usage = data["usage"]
finish_reason = data["choices"][0]["finish_reason"]

print(f"Model: {data['model']}")
print(f"Response: {message}")
print(f"Finish reason: {finish_reason}")
print(f"Tokens — prompt: {usage['prompt_tokens']}, "
      f"completion: {usage['completion_tokens']}, "
      f"total: {usage['total_tokens']}")
print(f"Latency: {elapsed:.2f}s")