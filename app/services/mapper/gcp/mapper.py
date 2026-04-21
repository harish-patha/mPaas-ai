from app.services.mapper.common.utils import map_service
from app.services.mapper.gcp.mapping import GCP_MAPPING


def map_gcp(data):

    nodes = data.get("nodes", [])
    edges = data.get("edges", [])

    mapped_nodes = []

    for node in nodes:
        original = node.get("service")

        if not original:
            service = "unknown"
            label = "Unknown Service"
        else:
            service = map_service(original, GCP_MAPPING)
            label = original

        mapped_nodes.append({
            "id": node.get("id"),
            "type": node.get("type", "unknown"),
            "service": service,
            "label": label,
            "category": node.get("type", "unknown")
        })

    return {
        "nodes": mapped_nodes,
        "edges": edges
    }