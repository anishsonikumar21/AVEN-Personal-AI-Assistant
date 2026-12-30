
from gtts import gTTS
import pygame
import tempfile
import os
import re
import time


def detect_language(text):
    # Hindi Devanagari detection
    if re.search(r"[\u0900-\u097F]", text):
        return "hi"

    # Common Roman Hinglish words
    hinglish_words = [
        "bhai", "kaise", "ho", "hai", "hain",
        "kya", "kaun", "mera", "meri", "aap",
        "mujhe", "tum", "karna", "karo", "batao",
        "nahi", "haan", "accha", "theek", "chahiye"
    ]

    words = set(re.findall(r"[a-zA-Z]+", text.lower()))

    if words.intersection(hinglish_words):
        return "hi"

    return "en"


def speak(text):

    if not text or not text.strip():
        return

    audio_file = None

    try:
        language = detect_language(text)

        print(f"🔊 AVEN voice language: {language}")

        # Generate speech
        with tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False
        ) as temp:
            audio_file = temp.name

        tts = gTTS(
            text=text,
            lang=language,
            slow=False,
            tld="co.in"
        )

        tts.save(audio_file)

        # Play generated speech
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.stop()
        pygame.mixer.music.unload()

    except Exception as error:
        print("❌ AVEN Voice Error:", repr(error))

    finally:
        if audio_file and os.path.exists(audio_file):
            try:
                os.remove(audio_file)
            except OSError:
                pass


if __name__ == "__main__":

    print("AVEN Multilingual Voice Test")

    speak("Hello Boss, how are you today?")

    speak("नमस्ते Boss, आप कैसे हैं?")

    speak("Bhai kaise ho? Main AVEN hoon.")

    print("Voice testing completed.")
