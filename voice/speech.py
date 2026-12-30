
import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import tempfile
import os
import numpy as np
import time


# ==========================================
# AVEN SPEECH RECOGNITION
# ==========================================

recognizer = sr.Recognizer()

recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8
recognizer.non_speaking_duration = 0.5


# ==========================================
# FIND MICROPHONE
# ==========================================

def get_microphone():

    try:
        devices = sd.query_devices()
        default_input = sd.default.device[0]

        if isinstance(default_input, (int, np.integer)):
            if default_input >= 0:
                device = devices[default_input]

                if device["max_input_channels"] > 0:
                    print("🎙️ Microphone device:", default_input)
                    print("🎙️ Microphone:", device["name"])
                    return int(default_input)

        for index, device in enumerate(devices):

            if device["max_input_channels"] > 0:
                print("🎙️ Microphone device:", index)
                print("🎙️ Microphone:", device["name"])
                return index

    except Exception as error:
        print("❌ Microphone detection error:", error)

    return None


MIC_DEVICE = get_microphone()


# ==========================================
# LISTEN AND RECOGNIZE SPEECH
# ==========================================

def listen():

    duration = 5
    temp_path = None

    try:

        if MIC_DEVICE is not None:
            device_info = sd.query_devices(MIC_DEVICE)
        else:
            device_info = sd.query_devices(kind="input")

        sample_rate = int(device_info["default_samplerate"])

        print("\n🎤 Listening... Speak now!")

        time.sleep(0.2)

        # Record audio in correct int16 format
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16",
            device=MIC_DEVICE
        )

        sd.wait()

        # Calculate actual microphone volume
        audio_float = audio_data.astype(np.float32) / 32768.0

        rms = float(np.sqrt(np.mean(audio_float ** 2)))

        print(f"🎚️ Microphone level: {rms:.5f}")

        if rms < 0.001:
            print("⚠️ Microphone volume too low.")
            return ""

        # Create temporary WAV file
        fd, temp_path = tempfile.mkstemp(suffix=".wav")
        os.close(fd)

        sf.write(
            temp_path,
            audio_data,
            sample_rate,
            format="WAV",
            subtype="PCM_16"
        )

        print("🧠 Understanding your language...")

        # Load recorded audio
        with sr.AudioFile(temp_path) as source:
            audio = recognizer.record(source)

        # Recognize Hindi and English
        languages = ["en-IN", "hi-IN"]

        for language in languages:

            try:

                text = recognizer.recognize_google(
                    audio,
                    language=language
                )

                if text:

                    text = text.strip().lower()

                    print("🌐 Language:", language)
                    print("🗣️ You:", text)

                    return text

            except sr.UnknownValueError:
                continue

            except sr.RequestError as error:

                print("❌ Google Speech Service Error:", error)
                return ""

        print("❌ AVEN could not understand you.")
        return ""

    except Exception as error:

        print("❌ Microphone Error:", error)
        return ""

    finally:

        if temp_path and os.path.exists(temp_path):

            try:
                os.remove(temp_path)

            except Exception:
                pass


# ==========================================
# WAIT FOR AVEN WAKE WORD
# ==========================================

def wait_for_aven():

    print("\n" + "=" * 50)
    print("🎧 AVEN IS WAITING...")
    print("🎙️ Say: HELLO AVEN")
    print("=" * 50)

    hello_words = [
        "hello",
        "hi",
        "hey aven",
        "hello aven",
        "hello heaven",
        "hey avin"
    ]

    while True:

        command = listen()

        if not command:
            continue

        print("👂 Heard:", command)

        for word in hello_words:

            if word in command:

                print("\n⚡ AVEN ACTIVATED!")
                return True


# ==========================================
# DIRECT SPEECH TEST
# ==========================================

if __name__ == "__main__":

    print("\n" + "=" * 50)
    print("🎤 AVEN SPEECH RECOGNITION TEST")
    print("=" * 50)

    print("Speak in Hindi or English.")
    print("Press CTRL+C to stop.")

    try:

        while True:

            text = listen()

            if text:
                print("✅ Recognized:", text)

    except KeyboardInterrupt:

        print("\n🛑 AVEN speech test stopped.")
