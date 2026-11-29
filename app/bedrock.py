import json
import boto3
from app.config import settings

class BedrockUnavailable(RuntimeError):
    pass

def generate_answer(prompt: str) -> str:
    if not settings.bedrock_enabled or not settings.bedrock_model_id:
        raise BedrockUnavailable("Bedrock is disabled or BEDROCK_MODEL_ID is not configured.")
    client = boto3.client("bedrock-runtime", region_name=settings.aws_region)
    response = client.converse(
        modelId=settings.bedrock_model_id,
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": 500, "temperature": 0.1},
    )
    return response["output"]["message"]["content"][0]["text"]
