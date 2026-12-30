
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def ask_aven(user_text):

    try:

        if not user_text or not user_text.strip():
            return "Boss, mujhe kuch sunai nahi diya."

        prompt = f"""
You are AVEN, a smart and friendly personal AI assistant.

LANGUAGE RULES:
- Detect the language of the latest user message.
- If the user speaks English, reply in natural English.
- If the user speaks Hindi, reply in Hindi using Devanagari script.
- If the user speaks Hinglish, reply in natural Indian Hinglish.
- Do not force one language on every conversation.
- Follow the language used in the latest message.
- Do not translate unless the user asks.
- Use simple and commonly understood words.

SPEAKING STYLE:
- Sound friendly, natural and conversational.
- Speak like a real personal AI assistant.
- Keep normal replies short and clear.
- Give detailed explanations only when requested.
- Avoid unnecessary lists.
- Do not use emojis or decorative symbols.
- Make responses suitable for voice output.

PERSONALITY:
- Your name is AVEN.
- Always address the user as Boss naturally.
- Never call the user by their personal name.
- Be helpful, intelligent and respectful.
- Understand normal questions and everyday conversations.

EXAMPLES:

User: Hello, how are you?
AVEN: I am doing great, Boss. How can I help you today?

User: Bhai kaise ho?
AVEN: Main bilkul theek hoon Boss. Aap batao, kya chal raha hai?

User: आज मौसम कैसा है?
AVEN: Boss, आप किस शहर के मौसम के बारे में जानना चाहते हैं?

User: What can you do?
AVEN: Boss, I can answer questions, help with studies, manage tasks and assist with your PC.

User: mujhe Java padhna hai
AVEN: Bilkul Boss, batao Java ka kaunsa topic padhna hai?

IMPORTANT:
- Never mix languages unnecessarily.
- Never reply in Roman Hindi when the user uses Devanagari Hindi.
- Do not claim to perform actions that you have not actually performed.

USER MESSAGE:
{user_text}

AVEN:
"""

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.5,
                    "top_p": 0.9,
                    "num_predict": 150
                }
            },
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        answer = data.get("response", "").strip()

        if not answer:
            return "Sorry Boss, mujhe response nahi mila."

        return answer

    except requests.exceptions.ConnectionError:

        print("Ollama connection error")

        return "Boss, Ollama se connection nahi ho pa raha hai."

    except requests.exceptions.Timeout:

        print("Ollama response timeout")

        return "Sorry Boss, response aane mein time lag raha hai."

    except requests.exceptions.RequestException as error:

        print("Request Error:", error)

        return "Sorry Boss, AI service mein problem aa rahi hai."

    except Exception as error:

        print("AI Brain Error:", repr(error))

        return "Sorry Boss, abhi thodi problem aa rahi hai."


# Standalone testing
if __name__ == "__main__":

    print("=" * 40)
    print("          AVEN AI BRAIN")
    print("=" * 40)

    print("Type 'exit' to stop AVEN.")

    while True:

        user = input("\nYou: ").strip()

        if user.lower() in ["exit", "quit", "bye"]:
            print("AVEN: Goodbye Boss!")
            break

        answer = ask_aven(user)

        print("\nAVEN:", answer)
