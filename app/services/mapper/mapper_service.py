from app.services.mapper.aws.mapper import map_aws
from app.services.mapper.azure.mapper import map_azure
from app.services.mapper.gcp.mapper import map_gcp

def map_all(data):
    return {
        "aws": map_aws(data.get("aws", {})),
        "azure": map_azure(data.get("azure", {})),
        "gcp": map_gcp(data.get("gcp", {}))
    }