import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import requests
import os
import openai

# ============ CONFIG ============
openai.api_key = "YOUR_OPENAI_API_KEY"
WEATHER_API = "YOUR_WEATHER_API_KEY"
# ================================

listener = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty("rate", 175)

def talk(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            audio = listener.listen(source)
            command = listener.recognize_google(audio)
            command = command.lower()
            print("You said:", command)
            return command
    except:
        return ""

def ai_response(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        return "Sorry, AI service is not available right now."

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API}&units=metric"
    data = requests.get(url).json()

    if data["cod"] != 200:
        return "City not found."

    temp = data["main"]["temp"]
    condition = data["weather"][0]["description"]
    return f"The temperature in {city} is {temp}°C with {condition}."

def run_jarvis():
    talk("Jarvis activated. How can I assist you?")

    while True:
        command = listen()

        # Greeting
        if "hello" in command or "hi" in command:
            talk("Hello! What can I do for you?")

        # Time
        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            talk("The current time is " + time)

        # Date
        elif "date" in command:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            talk("Today's date is " + date)

        # Wikipedia Search
        elif "wikipedia" in command:
            topic = command.replace("wikipedia", "")
            talk("Searching Wikipedia...")
            info = wikipedia.summary(topic, sentences=2)
            talk(info)

        # YouTube Play
        elif "play" in command:
            song = command.replace("play", "")
            talk("Playing " + song)
            pywhatkit.playonyt(song)

        # Weather
        elif "weather" in command:
            talk("Which city?")
            city = listen()
            weather = get_weather(city)
            talk(weather)

        # Open Apps
        elif "open chrome" in command:
            talk("Opening Chrome")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

        elif "open notepad" in command:
            talk("Opening Notepad")
            os.system("notepad.exe")

        elif "open vs code" in command:
            talk("Opening Visual Studio Code")
            os.startfile("C:\\Users\\YourUser\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")

        # AI Chat Mode
        elif "chat mode" in command or "ai mode" in command:
            talk("AI chat mode activated. Ask me anything.")
            question = listen()
            ans = ai_response(question)
            talk(ans)

        # Reminders
        elif "remind me" in command:
            reminder = command.replace("remind me", "")
            talk("Reminder saved.")
            with open("reminders.txt", "a") as f:
                f.write(reminder + "\n")

        # Exit
        elif "stop" in command or "bye" in command or "exit" in command:
            talk("Goodbye. Shutting down.")
            break

        # Fallback to AI
        else:
            ans = ai_response(command)
            talk(ans)


run_jarvis()
