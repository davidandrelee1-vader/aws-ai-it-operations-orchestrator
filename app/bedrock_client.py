import os
import boto3
from dotenv import load_dotenv

load_dotenv()

MODEL_ID = os.getenv("BEDROCK_MODEL_ID")
AWS_REGION = os.getenv("AWS_REGION")

def ask_model(prompt):

    if os.getenv("AI_MODE", "local") != "bedrock":
        return mock_response(prompt)

    client = boto3.client(
        "bedrock-runtime",
        region_name=AWS_REGION
    )

    response = client.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.2
        }
    )

    return response["output"]["message"]["content"][0]["text"]

def mock_response(prompt):
    return (
        "[MOCK RESPONSE - LOCAL TESTING ONLY]\n"
        "No AWS inference request was made."
    )