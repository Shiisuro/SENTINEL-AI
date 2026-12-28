import ollama

response = ollama.chat(
    model="qwen2.5:7b",
    messages=[
        {
            "role": "user",
            "content": "Explique simplement ce qu'est un agent IA autonome."
        }
    ]
)

print(response["message"]["content"])