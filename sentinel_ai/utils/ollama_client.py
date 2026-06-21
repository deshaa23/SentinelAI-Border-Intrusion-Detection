import requests

def generate_brief(prompt):

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        return response.json()["response"]

    except Exception as e:

        return f"Ollama unavailable: {str(e)}"