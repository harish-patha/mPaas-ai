def format_reactflow(data):

    nodes = []
    edges = []

    x = 0
    y = 0

    for i, node in enumerate(data.get("nodes", [])):

        node_id = node.get("id")
        if not node_id:
            continue  # skip bad nodes safely

        nodes.append({
            "id": str(node_id),

            "type": "cloudNode",

            "position": {
                "x": (i % 3) * 250,   # 🔥 better layout
                "y": (i // 3) * 120
            },

            "data": {
                "label": node.get("label", "Unknown"),
                "service": node.get("service", ""),
                "category": node.get("category", ""),

                "cloud": data.get("cloud", ""),

                "metadata": {
                    "scalable": True
                }
            }
        })

    for edge in data.get("edges", []):

        source = edge.get("source")
        target = edge.get("target")

        if not source or not target:
            continue  # skip bad edges

        edges.append({
            "id": f"e{source}-{target}",
            "source": str(source),
            "target": str(target),

            "type": "smoothstep",

      
            "label": edge.get("label", "")
        })

    return {
        "nodes": nodes,
        "edges": edges
    }