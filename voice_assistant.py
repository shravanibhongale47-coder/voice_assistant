import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize recognizer and TTS engine
listener = sr.Recognizer()
engine = pyttsx3.init()

def talk(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            print("You said:", command)
            return command
    except:
        return ""

def run_assistant():
    talk("Hello, I am your voice assistant. How can I help you?")
    
    while True:
        command = listen()

        # Greeting
        if "hello" in command or "hi" in command:
            talk("Hello! How can I assist you today?")

        # Time
        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            talk("The time is " + time)

        # Date
        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            talk("Today's date is " + date)

        # Google Search
        elif "search" in command:
            topic = command.replace("search", "").strip()
            talk("Searching for " + topic)
            webbrowser.open(f"https://www.google.com/search?q={topic}")

        # Exit
        elif "stop" in command or "bye" in command:
            talk("Goodbye!")
            break
        
        # Unrecognized command
        else:
            talk("Sorry, I didn't understand. Can you repeat?")

run_assistant()
