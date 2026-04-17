import random

from matplotlib import text


# Try importing TTS library

try:
    import pyttsx3

    TTS_AVAILABLE =  True

except ImportError:

    TTS_AVAILABLE = False

    print("Run: pip install pyttsx3")


def setup_tts():

    """Initialize text-to-speech"""

    if not TTS_AVAILABLE:

        return None
    
    
    try:

        engine = pyttsx3.init()

        engine.setProperty("rate", 150)

        engine.setProperty("volume", 0.9)

        return engine
    
    except:

        return None
    

def speak(engine, text):

    """Speak text or show fallback"""



    try:

            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
            del engine

    except Exception as e:

        print(f"[ERROR]: {e}")



def get_samples():

    """Fun phrases to try"""

    return [

        "Hello! I am your computer!",

        "Python is awesome!",

        "This is AI speacking!",

        "Welcome to the future!"

    ]


def main():

    print("AI VOICE LAB")

    print("============")



    engine = setup_tts()

    
    
    if engine:

        print("Voice ready! Try typing something...")

    else:

        print("No audio, but you can still learn something")



    speak(engine, "Hello! Type something for me to say!")



    while True:

        text = input("\n YOU: ").strip()



        if text.lower() == "exit":

            speak(engine, "Goodbye!")

            break

        elif text.lower() == "sample":

            phrase = random.choice(get_samples())

            print(f"{phrase}")
            speak(engine, phrase)

        elif text:

            speak(engine, text)

        else:

            print("Type 'sample' for ideas or 'exit' to quit")


if __name__ == "__main__":

    main()



