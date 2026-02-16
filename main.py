import ears
import brain
import mouth
import sys

def run_clara():
    mouth.speak("System online. I am ready.")

    while True:
        input("Press Enter to speak...")
        text = ears.listen_and_transcribe()

        if not text or not text.strip():
            print("I didn't hear anything")
            continue

        lowered = text.lower()
        if "exit" in lowered or "goodbye" in lowered:
            mouth.speak("Goodbye")
            sys.exit()

        response = brain.think(text)
        mouth.speak(response)

if __name__ == "__main__":
    run_clara()
