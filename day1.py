from groq import Groq

client = Groq(api_key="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")

while True:
    user_input = input("You: ")
    
    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    )
    
    print("AI:", chat.choices[0].message.content)
    print()