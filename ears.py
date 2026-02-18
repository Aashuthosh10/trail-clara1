import sounddevice as sd
import scipy.io.wavfile as wav
import whisper
import os
import numpy as np
import warnings
import time

# Suppress numpy warnings globally
warnings.filterwarnings("ignore")

# Load the Whisper model once at startup (not on every call)
print("Loading Whisper model...")
_model = whisper.load_model("base")
print("Whisper model loaded.")

def listen_and_transcribe():
    # Configuration
    FS = 44100       # Sample rate
    DURATION = 5     # Seconds to record
    FILENAME = "temp_audio.wav"

    print("Listening... (speak now)")

    # Record audio
    recording = sd.rec(int(DURATION * FS), samplerate=FS, channels=1, dtype='int16')
    sd.wait()

    print("Processing speech...")

    # Save to WAV file
    wav.write(FILENAME, FS, recording)

    # Transcribe using pre-loaded model
    start_time = time.time()
    result = _model.transcribe(FILENAME)
    end_time = time.time()

    text = result["text"].strip()

    print(f"You said: {text}")
    print(f"(Transcription took {end_time - start_time:.2f}s)")

    # Clean up temp file
    try:
        os.remove(FILENAME)
    except Exception:
        pass

    return text

if __name__ == "__main__":
    t = listen_and_transcribe()
    print("Transcribed:", t)
