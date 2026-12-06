import os
import time
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# The library reads NVIDIA_API_KEY from the environment automatically
llm = ChatNVIDIA(
    model = os.environ["CHAT_MODEL"],
    temperature=0.7,
    max_completion_tokens=500,
    # reasoning_effort=None
)

start = time.time()
response = llm.invoke("how are you?")
elapsed = time.time() - start

print(f"Response: {response.content}")
print(f"Metadata: {response.response_metadata}")
print(f"Latency: {elapsed:.2f}s")