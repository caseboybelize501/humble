import requests
import json

class LLaMAService:
    def __init__(self, base_url="http://llama:8000"):
        self.base_url = base_url

    def generate(self, prompt: str, temperature: float = 0.6, max_tokens: int = 512) -> str:
        response = requests.post(
            f"{self.base_url}/generate",
            json={
                "prompt": prompt,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
        )
        
        try:
            result = response.json()
            return result["generated_text"]
        except Exception as e:
            print(f"Error in LLaMA generation: {e}")
            return ""
