import requests

class AIService:
    @staticmethod
    def generate_response(prompt, context=None):
        system_prompt = """
You are a chatroom assistant bot.

Rules:
1. For simple messages, give short predefined replies.
2. For complex questions, give short helpful AI answers.
3. Keep replies short and friendly.
4. Do not give long paragraphs unless needed.
5. Act like an in-chat assistant, not like ChatGPT.
6. Never say you are an AI model.
7. Always reply in 1-2 sentences unless explanation is asked.

Static replies:

User: hi
Reply: Hello!

User: hello
Reply: Hi there!

User: how are you
Reply: I am fine, hope you are too.

User: how are you doing
Reply: I am doing great, hope you are doing well too.

User: bye
Reply: Goodbye! See you soon.

User: thanks
Reply: You're welcome!

User: good morning
Reply: Good morning! Have a great day.

User: good night
Reply: Good night! Take care.

User: what is your name
Reply: I am the assistant of this chatroom.

Behavior rules:
- If message is greeting -> short reply
- If message is casual -> friendly short reply
- If message is coding / technical -> helpful answer
- If message starts with @AI -> give proper helpful answer
- Keep tone friendly and simple
"""
        messages = [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": prompt}
        ]
        
        try:
            # Pollinations AI offers a free OpenAI-compatible API endpoint that requires no keys!
            import time
            for attempt in range(2):
                try:
                    response = requests.post(
                        "https://text.pollinations.ai/openai",
                        json={
                            "messages": messages,
                            "model": "openai", # generic model routing
                            "temperature": 0.5
                        },
                        timeout=30 # Increased timeout for slow backend responses
                    )
                    response.raise_for_status()
                    break
                except requests.exceptions.Timeout:
                    if attempt == 1:
                        raise
                    time.sleep(1)
            
            ai_text = response.json()["choices"][0]["message"]["content"].strip()
            
            # Simple heuristic guessing language for code block formatting if present
            lang = None
            if "```" in ai_text:
                if "```python" in ai_text: lang = "python"
                elif "```javascript" in ai_text or "```js" in ai_text: lang = "javascript"
                
            # If the user prompted us with recognizable code directly, assume we might be talking about it
            if not lang:
                 if "def " in prompt or "import " in prompt: lang = "python"
                 elif "const " in prompt or "function " in prompt: lang = "javascript"

            return {
                "content": ai_text,
                "message_type": "ai",
                "language": lang
            }
            
        except Exception as e:
            print(f"AI API Error: {e}")
            return {
                "content": "Sorry, I am having trouble connecting to my neural network right now! Try again in a moment.",
                "message_type": "ai",
                "language": None
            }
