import boto3
import json

# Initialize the Bedrock client
bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')  # Change region to us-west-2 to utilise the quotas your SA requested.

# Define the model ID for Claude Sonnet 4
model_id = 'us.anthropic.claude-sonnet-4-20250514-v1:0'

# Create a simple test prompt
prompt = "Hello! Can you tell me a fun fact about space?"

# Prepare the request body
request_body = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 200,
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ]
}

try:
    # Make the API call
    response = bedrock.invoke_model(
        modelId=model_id,
        body=json.dumps(request_body),
        contentType='application/json'
    )
    
    # Parse the response
    response_body = json.loads(response['body'].read())
    
    # Extract and print the generated text
    generated_text = response_body['content'][0]['text']
    print("Claude Sonnet 4 Response:")
    print(generated_text)
    
except Exception as e:
    print(f"Error calling Bedrock: {str(e)}")