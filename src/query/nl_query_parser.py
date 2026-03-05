import requests
import json
from typing import Dict, Any

def parse_nl_query(nl_question: str, variables: list) -> Dict[str, Any]:
    prompt = f"""
Parse this causal question into a formal query.
Question: {nl_question}
Available variables: {', '.join([f'{v}' for v in variables])}.
Identify query type and formal specification. Return JSON:
{{
  "query_type": "observational"|"interventional"|"counterfactual",
  "target_variable": "string",
  "conditioning_variables": [{{ "variable", "value" }}],
  "intervention_variable": "string"|null,
  "intervention_value": any|null,
  "counterfactual_value": any|null,
  "observed_values": [{{ "variable", "value" }}]|null,
  "ambiguities": ["string"]
}}
"""
    
    response = requests.post(
        "http://llama:8000/generate",
        json={
            "prompt": prompt,
            "temperature": 0.1,
            "max_tokens": 256
        }
    )
    
    try:
        result = response.json()
        return json.loads(result["generated_text"])
    except Exception as e:
        print(f"Error in NL parsing: {e}")
        return {}
