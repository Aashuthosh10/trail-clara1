import pyttsx3

# Initialize the TTS engine once at module load
_engine = pyttsx3.init()
_engine.setProperty("rate", 170)

# Select voice: prefer Zira, then any female voice, else use default
voices = _engine.getProperty("voices")
chosen_voice_id = None

for v in voices:
    name = (getattr(v, "name", "") or "").lower()
    vid = (getattr(v, "id", "") or "").lower()
    if "zira" in name or "zira" in vid:
        chosen_voice_id = getattr(v, "id", None)
        break

if chosen_voice_id is None:
    for v in voices:
        name = (getattr(v, "name", "") or "").lower()
        vid = (getattr(v, "id", "") or "").lower()
        gender = (getattr(v, "gender", "") or "").lower() if hasattr(v, "gender") else ""
        if "female" in name or "female" in vid or "female" in gender:
            chosen_voice_id = getattr(v, "id", None)
            break

if chosen_voice_id is not None:
    _engine.setProperty("voice", chosen_voice_id)

def speak(text):
    print(f"Clara: {text}")
    _engine.say(text)
    _engine.runAndWait()
