import os
import openai

try:
    api_key = os.getenv("ACTUAL_ENV_VAR_NAME")
    openai.api_key = api_key

    response = openai.Completion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello how you are doing?"},
        ],
    )
    
    print(response.choices[0].message["content"])

except Exception as e:
    print(f"Error: {e}")
