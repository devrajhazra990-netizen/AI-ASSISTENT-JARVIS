
import sounddevice as sd
import vosk
import json
import queue
import requests

from speak import speak

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

# Load Vosk speech recognition model
print("Loading speech recognition model...")

model = vosk.Model("vosk-model-small-en-us-0.15")
recognizer = vosk.KaldiRecognizer(model, 16000)

audio_queue = queue.Queue()


# Send text to Ollama and get AI response
def ask_ollama(question):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        result = response.json()

        return result.get("response", "Sorry, I could not generate a response.")

    except requests.exceptions.RequestException as error:
        print("Ollama connection error:", error)
        return "I cannot connect to my AI brain. Please check Ollama."


# Microphone callback
def callback(indata, frames, time, status):
    if status:
        print(status)

    audio_queue.put(bytes(indata))


# Start JARVIS
print("JARVIS ! ready to go")
speak("Hello sir . I am JARVIS .how can i help you?")

try:
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):

        print("Listening... Press Ctrl+C to stop.")

        
        while True:
            audio_data = audio_queue.get()

            if recognizer.AcceptWaveform(audio_data):
                result = json.loads(recognizer.Result())
                user_text = result.get("text", "")

                if user_text:
                    print("\nYou:", user_text)
                    print("JARVIS is thinking...")

                    ai_response = ask_ollama(user_text)

                    print("JARVIS:", ai_response)
                    print("Starting voice output...")

                    speak(ai_response)

                    print("Voice output finished.")

except KeyboardInterrupt:
    print("\nStopping JARVIS. Goodbye!")
