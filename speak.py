
import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")

for index, voice in enumerate(voices):
    print(f"Voice {index}: {voice.name}")
    print(f"ID: {voice.id}")
    print("-" * 40)

