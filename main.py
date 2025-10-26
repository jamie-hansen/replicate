import os
import replicate

# Load your token from Replit Secrets
token = os.environ["REPLICATE_API_TOKEN"]
client = replicate.Client(api_token=token)

# Example: run a small model test
output = client.run(
    "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
    input={"prompt": "a watercolor painting of a blue violin"}
)

print(output)
