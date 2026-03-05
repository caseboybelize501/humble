import requests
import json
from typing import Dict, Any

def explain_result(nl_query: str, formal_result: Dict[str, Any]) -> str:
    prompt = f"""
Explain this causal analysis result to a non-technical stakeholder.
Query: {nl_query}. Result: {json.dumps(formal_result)}.
Include: what was found, what it means in practice,
confidence level, key assumptions made, what would invalidate this.
Maximum 200 words. Avoid statistical jargon.
"""
    
    response = requests.post(
        "http://llama:8000/generate",
        json={
            "prompt": prompt,
            "temperature": 0.4,
            "max_tokens": 400
        }
    )
    
    try:
        result = response.json()
        return result["generated_text"]
    except Exception as e:
        print(f"Error in NL explanation: {e}")
        return "Could not generate explanation"
