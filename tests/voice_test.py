import asyncio
import edge_tts
import os

async def test_voice():
    text = "Hello Boss. Main AVEN hoon. Aap batao, aaj kya karna hai?"

    voice = "hi-IN-SwaraNeural"

    output_file = "aven_voice_test.mp3"

    communicate = edge_tts.Communicate(
        text,
        voice
    )

    await communicate.save(output_file)

    print("✅ Voice generated successfully!")
    print("🔊 Playing AVEN voice...")

    os.startfile(output_file)


asyncio.run(test_voice())