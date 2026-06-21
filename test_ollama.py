# test_ollama.py

from sentinel_ai.utils.ollama_client import generate_brief

response = generate_brief(
    "Two persons detected near border fencing. Medium risk."
)

print(response)