import ollama
conversation = []
def ask_ai(text):
    conversation.append({
            "role": "user",
            "content": text
        })
    
    response = ollama.chat(
        model="llama3.2:1b",
        messages=conversation
    )

    answer = response["message"]["content"]
    conversation.append({
            "role": "assistant",
            "content": answer
        })
    
    return answer


