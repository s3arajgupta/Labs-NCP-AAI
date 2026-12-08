import httpx
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["NVIDIA_API_KEY"]
CHAT_MODEL = os.environ["CHAT_MODEL"]
BASE_URL = "https://integrate.api.nvidia.com/v1"

response = httpx.post(
    f"{BASE_URL}/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "model": f"{CHAT_MODEL}",
        "messages": [{"role": "user", "content": "Say hello."}],
        "max_tokens": 1000,
    },
    timeout=30.0,
)

print(response.status_code)
print(response.json()["choices"][0]["message"]["content"])