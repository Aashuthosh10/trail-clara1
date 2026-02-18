"""
mic_check.py — Quick microphone test.
Records 3 seconds of audio and plays it back to verify the mic is working.
"""
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np

FS = 44100
DURATION = 3
FILENAME = "mic_test.wav"

print("=== Microphone Check ===")
print(f"Recording {DURATION} seconds... speak now!")

recording = sd.rec(int(DURATION * FS), samplerate=FS, channels=1, dtype='int16')
sd.wait()
print("Recording done.")

wav.write(FILENAME, FS, recording)
print(f"Saved to {FILENAME}")

# Check if anything was captured (not just silence)
volume = np.abs(recording).mean()
print(f"Average volume level: {volume:.1f}")

if volume < 10:
    print("WARNING: Very low volume — microphone may not be working or is muted.")
else:
    print("Microphone seems to be working fine!")

print("\nPlaying back recording...")
data, rate = wav.read(FILENAME)
sd.play(data, rate)
sd.wait()
print("Playback done.")

import os
try:
    os.remove(FILENAME)
except Exception:
    pass
