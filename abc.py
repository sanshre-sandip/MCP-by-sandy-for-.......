from openai import OpenAI

client = OpenAI(
    base_url="http://208.73.202.250:19514/v1",
    api_key="YOUR_API_KEY"
)

response = client.chat.completions.create(
    model="qwen2.5:7b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, who are you?"}
    ]
)

print(response.choices[0].message.content)