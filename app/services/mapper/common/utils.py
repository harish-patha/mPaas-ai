def normalize_service(name: str) -> str:
    if not name:
        return "unknown"
    return name.lower().replace(" ", "_")


def map_service(original: str, mapping: dict):
    if not original:
        return "unknown"
    return mapping.get(original, normalize_service(original))