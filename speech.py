import os
import sys
import json
import pyaudio
from vosk import Model, KaldiRecognizer
import parse

p = pyaudio.PyAudio()
stream=''
model=Model
recognizer=KaldiRecognizer

def load():
    global model
    global recognizer
    global stream
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
    model_path = "vosk-model-en-us-0.22"
    if not os.path.exists(model_path):
        print(f"Model not found at {model_path}")
        sys.exit(1)

    model = Model(model_path)
    stream.start_stream()

    recognizer = KaldiRecognizer(model, 16000)

    print("Ready!")
def main():
    try:
        while True:
            data = stream.read(4000, exception_on_overflow=False)
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                print("Input:", result.get("text", ""))
                if result:
                    parse.main()
    except KeyboardInterrupt:
        print("Stopped.")

    stream.stop_stream()
    stream.close()
    p.terminate()