import ollama


client = ollama.Client(
    host="http://172.21.0.1:11434"
)


response = client.chat(
    model="phi3:mini",
    messages=[
        {
            "role": "user",
            "content": "Explain what RAM is in simple words"
        }
    ]
)


print(response["message"]["content"])
