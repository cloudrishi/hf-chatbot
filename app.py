import gradio as gr
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"

def chat(user_message: str, history: list):
    messages = []
    for message in history:
        # Extract content whether it's a string or Gradio's list of dicts
        content = message["content"]
        if isinstance(content, list):
            content = content[0]["text"]

        messages.append({
            "role": message["role"],
            "content": content
        })

    messages.append({"role": "user", "content": user_message})
    
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "messages": messages,
            "stream": False
        }
    )

    response.raise_for_status()
    result = response.json()
    return result["message"]["content"]


demo = gr.ChatInterface(
    fn=chat,
    title="🦙 Llama 3.2 Chatbot",
    description="Local AI chatbot powered by Llama 3.2 via Ollama",
    examples=[
        "What is the difference between AI and ML?",
        "Explain microservices in simple terms.",
        "What is a transformer model?",
    ],
)

if __name__ == "__main__":
    demo.launch()