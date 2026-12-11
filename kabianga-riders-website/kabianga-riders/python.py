python
import datetime
import webbrowser
import os
import random
import math

# Voice libraries
try:
    import speech_recognition as sr
    import pyttsx3
    VOICE_AVAILABLE = True
except ImportError:
    VOICE_AVAILABLE = False

# Initialize speech engine
if VOICE_AVAILABLE:
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)


def speak(text):
    print("PRES 1:", text)

    if VOICE_AVAILABLE:
        engine.say(text)
        engine.runAndWait()


def greeting():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning. I am PRES 1.")
    elif hour < 18:
        speak("Good afternoon. I am PRES 1.")
    else:
        speak("Good evening. I am PRES 1.")

    speak("Your personal desktop assistant is ready.")


def get_time():
    now = datetime.datetime.now()
    speak("The current time is " + now.strftime("%I:%M %p"))


def get_date():
    today = datetime.datetime.now()
    speak("Today is " + today.strftime("%A, %d %B %Y"))


def calculator():
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                speak("Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            speak("Invalid operator.")
            return

        speak("The answer is " + str(result))

    except ValueError:
        speak("Please enter valid numbers.")


def google_search():
    query = input("What should I search for? ")
    webbrowser.open(
        "https://www.google.com/search?q=" + query.replace(" ", "+")
    )
    speak("Opening Google search.")


def open_youtube():
    webbrowser.open("https://www.youtube.com")
    speak("Opening YouTube.")


def open_github():
    webbrowser.open("https://github.com")
    speak("Opening GitHub.")


def random_fact():
    facts = [
        "The human brain contains billions of neurons.",
        "Python is one of the most popular programming languages.",
        "The Earth travels around the Sun.",
        "A group of stars forming a pattern is called a constellation.",
        "Octopuses have three hearts."
    ]

    speak(random.choice(facts))


def listen():
    if not VOICE_AVAILABLE:
        speak("Voice recognition libraries are not installed.")
        return

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            speak("I am listening.")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5)

        command = recognizer.recognize_google(audio)
        print("You:", command)
        process_command(command.lower())

    except sr.WaitTimeoutError:
        speak("I did not hear anything.")
    except sr.UnknownValueError:
        speak("I could not understand that.")
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
    except Exception as error:
        speak("Microphone error: " + str(error))


def process_command(command):

    if "hello" in command:
        speak("Hello. How can I help you?")

    elif "time" in command:
        get_time()

    elif "date" in command:
        get_date()

    elif "youtube" in command:
        open_youtube()

    elif "github" in command:
        open_github()

    elif "search" in command:
        google_search()

    elif "joke" in command:
        speak("Why did the computer go to the doctor? It had a virus!")

    elif "fact" in command:
        random_fact()

    elif "calculator" in command:
        calculator()

    elif "exit" in command or "shutdown" in command:
        speak("Goodbye. PRES 1 shutting down.")
        exit()

    else:
        speak("I do not know that command yet.")


def menu():
    print("""
========================================
             PRES 1 AI
========================================
  1. Talk to PRES 1
  2. Voice assistant
  3. Check time
  4. Check date
  5. Calculator
  6. Google search
  7. Open YouTube
  8. Open GitHub
  9. Random fact
  0. Exit
========================================
""")


def main():

    print("""
========================================
       INITIALIZING PRES 1
========================================
       PERSONAL AI ASSISTANT
========================================
""")

    greeting()

    while True:
        menu()

        choice = input("Select an option: ")

        if choice == "1":
            command = input("You: ").lower()
            process_command(command)

        elif choice == "2":
            listen()

        elif choice == "3":
            get_time()

        elif choice == "4":
            get_date()

        elif choice == "5":
            calculator()

        elif choice == "6":
            google_search()

        elif choice == "7":
            open_youtube()

        elif choice == "8":
            open_github()

        elif choice == "9":
            random_fact()

        elif choice == "0":
            speak("PRES 1 is shutting down. Goodbye!")
            break

        else:
            speak("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
