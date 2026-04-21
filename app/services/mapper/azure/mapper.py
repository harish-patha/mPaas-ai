from app.services.mapper.common.utils import map_service
from app.services.mapper.azure.mapping import AZURE_MAPPING


def map_azure(data):

    nodes = data.get("nodes", [])
    edges = data.get("edges", [])

    mapped_nodes = []

    for node in nodes:
        original = node.get("service")

        mapped_nodes.append({
            "id": node.get("id"),
            "type": node.get("type", "unknown"),
            "service": map_service(original, AZURE_MAPPING),
            "label": original or "Unknown Service",
            "category": node.get("type", "unknown")
        })

    return {
        "nodes": mapped_nodes,
        "edges": edges
    }