from app.core.llm_factory import get_llm
from app.services.parser.json_parser import parse_llm_output
import json
import time


class ArchitectureOrchestrator:

    def __init__(self):
        self.parser = parse_llm_output
        self.max_retries = 3

    def generate(self, description: str, provider: str = None):
        try:
            llm = get_llm(provider)

            architecture = self._generate_with_retry(
                llm,
                self._build_prompt(description)
            )

            self._normalize_structure(architecture)
            self._validate(architecture)
            self._ensure_unique_ids(architecture)
            self._ensure_connected_graph(architecture)

            explanation = self._generate_with_retry(
                llm,
                self._build_explanation_prompt(architecture)
            )

            self._validate_explanation(explanation)

            return {
                "status": "success",
                "data": {
                    "visual": architecture,
                    "explanation": explanation
                }
            }

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }

    def _generate_with_retry(self, llm, prompt: str):
        last_error = None

        for _ in range(self.max_retries):
            raw = llm.generate(prompt)

            if not raw:
                continue

            try:
                return self._safe_parse(raw)
            except Exception as e:
                last_error = e
                time.sleep(1)

        raise ValueError(f"LLM failed: {str(last_error)}")

    def _safe_parse(self, text: str) -> dict:
        cleaned = self._clean_llm_output(text)

        try:
            return self.parser(cleaned)
        except Exception:
            return json.loads(cleaned)

    def _clean_llm_output(self, text: str) -> str:
        text = text.strip()

        if text.startswith("```"):
            parts = text.split("```")
            text = parts[1] if len(parts) > 1 else parts[0]

        start = text.find("{")
        end = text.rfind("}") + 1

        if start == -1 or end == -1:
            raise ValueError("Invalid JSON from LLM")

        return text[start:end]

    def _normalize_structure(self, data: dict):
        for cloud in ["aws", "azure", "gcp"]:
            if cloud not in data:
                data[cloud] = {"nodes": [], "edges": []}

    def _validate(self, data: dict):
        for cloud in ["aws", "azure", "gcp"]:
            nodes = data[cloud].get("nodes", [])
            edges = data[cloud].get("edges", [])

            for node in nodes:
                if not isinstance(node, dict):
                    raise ValueError("Node must be object")

                if not all(k in node for k in ["id", "type", "position", "data"]):
                    raise ValueError("Invalid node structure")

                pos = node["position"]
                if not isinstance(pos.get("x"), (int, float)) or not isinstance(pos.get("y"), (int, float)):
                    raise ValueError("Invalid node position")

                d = node["data"]
                if not all(k in d for k in ["label", "service", "category", "cloud"]):
                    raise ValueError("Invalid node data")

            for edge in edges:
                if not all(k in edge for k in ["id", "source", "target"]):
                    raise ValueError("Invalid edge structure")

    def _ensure_unique_ids(self, data: dict):
        seen = set()

        for cloud in ["aws", "azure", "gcp"]:
            for node in data[cloud]["nodes"]:
                if node["id"] in seen:
                    node["id"] = f"{cloud}-{node['id']}"
                seen.add(node["id"])

            for edge in data[cloud]["edges"]:
                if edge["id"] in seen:
                    edge["id"] = f"{cloud}-{edge['id']}"
                seen.add(edge["id"])

    def _ensure_connected_graph(self, data: dict):
        for cloud in ["aws", "azure", "gcp"]:
            nodes = data[cloud]["nodes"]
            edges = data[cloud]["edges"]

            if not nodes:
                continue

            connected = set()

            for e in edges:
                connected.add(e["source"])
                connected.add(e["target"])

            for node in nodes:
                if node["id"] not in connected:
                    raise ValueError(f"Unconnected node detected in {cloud}: {node['id']}")

    def _validate_explanation(self, explanation: dict):
        if not isinstance(explanation, dict):
            raise ValueError("Explanation must be JSON")

        if "summary" not in explanation or "justification" not in explanation:
            raise ValueError("Invalid explanation format")

    def _build_prompt(self, description: str) -> str:
        return f"""
You are an expert cloud architect.

Design a complete, production-ready architecture based entirely on the application description.

APPLICATION:
{description}

Interpret the system deeply and infer all required components, including compute, data, storage, networking, security, and supporting services.

Each cloud must be designed independently using its own native services and ecosystem patterns. The architecture for AWS, Azure, and GCP should not be identical and should reflect how systems are realistically built on each platform.

Use only real, official cloud services. Service names must be accurate and specific.
All components must be represented using concrete, deployable cloud services.

Each part of the system should be mapped to an actual cloud service that can be provisioned and priced.

The design should be specific enough that it can be directly used for infrastructure provisioning, cost estimation, and deployment without requiring reinterpretation.

Service names must be precise and reflect real offerings from AWS, Azure, or GCP.

Connections must represent real runtime interactions between components.

Every node must be connected through meaningful relationships.

Return architecture in the following JSON format:

{{
  "aws": {{
    "nodes": [],
    "edges": []
  }},
  "azure": {{
    "nodes": [],
    "edges": []
  }},
  "gcp": {{
    "nodes": [],
    "edges": []
  }}
}}

Each node:
{{
  "id": "unique_id",
  "type": "cloudNode",
  "position": {{ "x": number, "y": number }},
  "data": {{
    "label": "clear role",
    "service": "official service name",
    "category": "compute|database|storage|ai|network|cache|messaging|auth",
    "cloud": "aws|azure|gcp"
  }}
}}

Each edge:
{{
  "id": "unique_id",
  "source": "node_id",
  "target": "node_id",
  "type": "smoothstep",
  "label": "interaction description"
}}

All IDs must be globally unique.

Return only valid JSON.
"""

    def _build_explanation_prompt(self, data) -> str:
        return f"""
Explain why each service is used in the architecture.

DATA:
{json.dumps(data)}

Return only JSON:

{{
  "summary": "high-level explanation",
  "justification": {{
    "aws": [{{"service": "string", "reason": "string"}}],
    "azure": [{{"service": "string", "reason": "string"}}],
    "gcp": [{{"service": "string", "reason": "string"}}]
  }}
}}
"""