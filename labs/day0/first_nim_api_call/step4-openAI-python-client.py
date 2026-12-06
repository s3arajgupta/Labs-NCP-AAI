import os
import time
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["NVIDIA_API_KEY"],
)

start = time.time()
response = client.chat.completions.create(
    model = os.environ["CHAT_MODEL"],
    messages=[
        {"role": "system", "content": "You are a helpful assistant. Be concise."},
        {"role": "user", "content": "how are you?"},
    ],
    max_tokens=512,
    temperature=0.7,
)
elapsed = time.time() - start

print(f"Model: {response.model}")
print(f"Response: {response.choices[0].message.content}")
print(f"Finish reason: {response.choices[0].finish_reason}")
print(f"Tokens — prompt: {response.usage.prompt_tokens}, "
      f"completion: {response.usage.completion_tokens}, "
      f"total: {response.usage.total_tokens}")
print(f"Latency: {elapsed:.2f}s")