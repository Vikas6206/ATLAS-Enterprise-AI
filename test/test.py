import os
import json
import boto3
from dotenv import load_dotenv

load_dotenv()

#create AWS client for Bedrock runtime using boto3 with credentials from environment variables
client = boto3.client(
    "bedrock-runtime",
    region_name=os.getenv('AWS_REGION'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
)

# Test 1: Amazon Embedding model

model_id = os.getenv("BEDROCK_EMBED_MODEL")
if not model_id:
    raise ValueError("BEDROCK_EMBED_MODEL must be set in the environment or .env file")



embedding_response = client.invoke_model(
    modelId=model_id,
   
    body=json.dumps({
        "inputText": "What is the capital of France?",
        "normalize": True
    }),
    contentType="application/json",
    accept="application/json"
)    

embedding_response = json.loads(embedding_response['body'].read())

print("Embedding Response from Amazon Titan model :")
print(embedding_response)
print("Embedding Response from Amazon Titan model:")
print(embedding_response["embedding"])


# Test 2: Amazon LLM chat model
conversational_response = client.converse(
    modelId=os.getenv("BEDROCK_CHAT_MODEL"),
   messages=[    
        {
            "role": "user",
            "content": [{"text": "Explain CRAG in 1 sentence ?"}]
        }
    ],
    inferenceConfig={"maxTokens" : 200}

)
print("Conversational Response from Amazon Titan model:")
print(conversational_response["output"])

