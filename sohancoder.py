<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> backup-work
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

# Text to speech
def speak(text):
    engine.say(text)
    engine.runAndWait()


# Speech recognition
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)

            print("You said:", text)
            return text.lower()

        except sr.UnknownValueError:
            print("Could not understand audio")
            return ""

        except sr.RequestError:
            print("Speech service unavailable")
            return ""

# Execute commands
def run_command():
    command = listen()

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "who are you" in command:
        speak("I am your personal Python voice assistant.")

    elif "your name" in command:
        speak("My name is Sohan Assistant.")

    elif "wow" in command:
        speak("Wow! What a surprise!")
        webbrowser.open("https://www.xnxx.com")

    elif "stop" in command or "exit" in command:
        speak("Goodbye")
        return False

    else:
        speak("Sorry, I did not understand.")

    return True


# Main program
speak("Voice assistant is ready")

while True:
    if not run_command():
<<<<<<< HEAD
        break
=======

>>>>>>> d75261d777fd56e725b3812c3065ee87eb3bbcf5
=======
        break
>>>>>>> backup-work
