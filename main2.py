import pyttsx3

import time

def talk(words):

    print(f"🎙️ Speaking: {words}")

    try:

        # 1. Start fresh

        engine = pyttsx3.init()


        # 2. Set properties every time

        engine.setProperty('rate', 150)


        # 3. Speak

        engine.say(words)

        engine.runAndWait()


        # 4. CRITICAL: Stop and delete the engine object

        engine.stop()

        del engine


    except Exception as e:

        print(f"❌ Error: {e}")

def main():

    print("🤖 REBOOTED VOICE LAB")

    print("Type 'exit' to stop.")


    while True:

        msg = input("\n🎤 Say something: ").strip()


        if msg.lower() == 'exit':

            break


        if msg:

            talk(msg)

            # Short pause to let the OS release the audio driver

            time.sleep(0.1)

if __name__ == "__main__":

    main()