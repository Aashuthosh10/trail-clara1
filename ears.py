import sounddevice as sd
import scipy.io.wavfile as wav
import whisper
import os
import numpy as np

def listen_and_transcribe():
    # Suppress numpy warnings
    import warnings
    warnings.filterwarnings("ignore")

    # Configuration
    FS = 44100  # Sample rate
    DURATION = 5  # Seconds to record
    FILENAME = "temp_audio.wav"

    # Record audio (sounddevice)
    recording = sd.rec(int(DURATION * FS), samplerate=FS, channels=1, dtype='int16')
    sd.wait()

    # Save to file (scipy)
    wav.write(FILENAME, FS, recording)

    # Load Whisper model and transcribe
    model = whisper.load_model("base")

    import time
    start_time = time.time()
    result = model.transcribe(FILENAME)
    end_time = time.time()

    text = result["text"]

    # Print transcription time
    print(f"Transcription time: {end_time - start_time:.2f}s")

    # Clean up
    try:
        os.remove(FILENAME)
    except:
        pass
    
    # Return the transcribed text
    return text

if __name__ == "__main__":
    listen_and_transcribe()
