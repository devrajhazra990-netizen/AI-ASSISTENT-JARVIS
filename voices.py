
import pyttsx3

engine = pyttsx3.init("sapi5")

voices = engine.getProperty("voices")

print("Available Windows voices:")

for index, voice in enumerate(voices):
    print(index, voice.name)
    print(voice.id)
    print("--------------------")
