import os
import replicate

# Load your token from Replit Secrets
token = os.environ["REPLICATE_API_TOKEN"]
client = replicate.Client(api_token=token)

# Example: run a small model test
output = client.run(
    "stability-ai/sdxl:8b9ab7...",
    input={"prompt": "a watercolor painting of a blue violin"}
)

print(output)
