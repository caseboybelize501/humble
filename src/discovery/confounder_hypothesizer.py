import requests
import json
from typing import List, Dict, Any

def hypothesize_confounders(pattern_description: str, variables: List[str], domain_context: str) -> List[Dict[str, Any]]:
    prompt = f"""
You are a causal inference expert. A causal discovery algorithm found
a suspicious pattern: {pattern_description}.
Variables in dataset: {', '.join(variables)}.
Domain context: {domain_context}.
The pattern may indicate an unmeasured common cause (confounder).
Hypothesize up to 3 plausible unmeasured confounders.
Return JSON: {{ "confounders": [{{ "name", "description", "affects_variables": [string], "measurement_suggestion": string, "plausibility": 0-1 }}] }}
"""
    
    response = requests.post(
        "http://llama:8000/generate",
        json={
            "prompt": prompt,
            "temperature": 0.6,
            "max_tokens": 512
        }
    )
    
    try:
        result = response.json()
        return json.loads(result["generated_text"])
    except Exception as e:
        print(f"Error in confounder hypothesis: {e}")
        return []
