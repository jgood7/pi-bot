import whisper
import sounddevice as sd
import numpy as np
import tempfile
from scipy.io import wavfile
import time
import parse  # your existing module
import os

# Load model once
model = whisper.load_model("base")  # "small" or "medium" is better

def record_audio(duration=5, samplerate=16000):
    print(f"Recording for {duration}s...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()
    print("Recording finished")
    return audio, samplerate

def transcribe_audio(audio, samplerate):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        temp_path = f.name
        wavfile.write(temp_path, samplerate, audio)

    try:
        result = model.transcribe(audio=temp_path)
        return result.get("text", "")
    finally:
        os.remove(temp_path)  # Clean up after

def main():
    try:
        while True:
            audio, sr = record_audio(duration=4)
            text = transcribe_audio(audio, sr)
            if text:
                text = text.lower().strip()
                if text.startswith("the"):
                    text = text[4:]
                if text.endswith("the"):
                    text = text[:-4]
                print("Input:", text)
                parse.main(text)
            time.sleep(0.5)  # Short pause before next recording
    except KeyboardInterrupt:
        print("Stopped.")

if __name__ == "__main__":
    main()
