import ollama

def think(user_input):
    print("Clara is thinking...")
    response = ollama.chat(model='clara', messages=[
        {
            'role': 'user',
            'content': user_input,
        },
    ])
    answer = response['message']['content']
    print(answer)
    return answer