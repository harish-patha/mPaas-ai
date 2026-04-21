import json

def parse_llm_output(output: str):
    try:
        return json.loads(output)

    except json.JSONDecodeError:
        cleaned = output.strip()

        # remove markdown blocks if LLM adds them
        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()

        return json.loads(cleaned)