import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)

    voices = engine.getProperty("voices")
    chosen_voice_id = None

    # Prefer Zira if available
    for v in voices:
        name = (getattr(v, "name", "") or "").lower()
        vid = (getattr(v, "id", "") or "").lower()
        if "zira" in name or "zira" in vid:
            chosen_voice_id = getattr(v, "id", None)
            break

    # Otherwise pick the first available female voice (best-effort)
    if chosen_voice_id is None:
        for v in voices:
            name = (getattr(v, "name", "") or "").lower()
            vid = (getattr(v, "id", "") or "").lower()
            gender = (getattr(v, "gender", "") or "").lower() if hasattr(v, "gender") else ""
            if "female" in name or "female" in vid or "female" in gender:
                chosen_voice_id = getattr(v, "id", None)
                break

    if chosen_voice_id is not None:
        engine.setProperty("voice", chosen_voice_id)

    engine.say(text)
    engine.runAndWait()
