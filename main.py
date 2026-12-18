import os
from openai import OpenAI

# OpenAI Compatible API demonstration
# This script works with OpenAI, Groq, Mistral, Ollama, or any other provider
# that implements the OpenAI-compatible endpoint structure by simply changing
# the base_url and api_key environment variables.

client = OpenAI(
    # Default falls back to OpenAI, but can be pointed to LocalAI, Ollama, Groq, etc.
    base_url=os.environ.get("AI_BASE_URL", "https://api.openai.com/v1"),
    api_key=os.environ.get("AI_API_KEY", "your-api-key-here"),
)

model_name = os.environ.get("AI_MODEL", "gpt-3.5-turbo")

print(f"-> Connecting to endpoint: {client.base_url}")
print(f"-> Using model: {model_name}\n")

try:
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a helpful technical assistant."},
            {"role": "user", "content": "Explain OpenAI Compatible API in one sentence."}
        ],
        temperature=0.7,
    }
    
    print("--- Response Received ---")
    print(response.choices[0].message.content)
    
except Exception as e:
    print(f"Error connecting to the API: {e}")
    print("Make sure AI_BASE_URL and AI_API_KEY environment variables are correctly set if using an alternative provider.")
