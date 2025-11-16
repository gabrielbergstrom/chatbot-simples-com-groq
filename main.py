import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

mensagens = [{
    "role": "system",
    "content": "voce e um assistende de programacao com python"
    }]

while True:
    user_input = input("Você: ")
    if user_input.lower() == "sair":
        print("Chatbot: Até mais!")
        break

    mensagens.append({
        "role": "user",
        "content": user_input
        })

    resposta = client.chat.completions.create(
        model="llama-3.1-8b-instant", 
        messages=mensagens
    )

    conteudo = resposta.choices[0].message.content
    print("Chatbot:", conteudo)

    mensagens.append({
        "role": "assistant",
        "content": conteudo})