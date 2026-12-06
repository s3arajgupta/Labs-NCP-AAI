import os
key = os.environ.get("NVIDIA_API_KEY")
assert key and key.startswith("nvapi-"), f"NVIDIA_API_KEY not set correctly. Got: {key!r}"
print("API key is set.")