import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import datetime
import time
import openai

# 🔑 API KEY
openai.api_key = "YOUR_API_KEY_HERE"

engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

FILE_NAME = "memory.txt"
last_time = time.time()

# 🔊 VOICE FIX
def talk(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# 🎧 LISTEN
def listen():
    global last_time
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You:", command)
        last_time = time.time()
        return command
    except:
        return ""

# 🧠 AI RESPONSE
def ai_answer(q):
    try:
        res = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": q}]
        )
        return res['choices'][0]['message']['content']
    except:
        return "Internet ya API error hai"

# 💾 MEMORY SAVE
def save_memory(q, a):
    with open(FILE_NAME, "a") as f:
        f.write(f"You: {q}\nJarvis: {a}\n\n")

# ⏰ IDLE TALK
def idle_check():
    if time.time() - last_time > 60:
        talk("Ritik ji, aap chup ho gaye... main wait kar raha hoon")
        
# 🚀 MAIN
def run_jarvis():
    command = listen()

    if command == "":
        return

    # 🔴 STOP
    if "stop" in command:
        talk("Goodbye Ritik ji")
        exit()

    # ⏰ TIME
    elif "time" in command:
        t = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"Time is {t}")

    # 🌐 YOUTUBE
    elif "youtube" in command:
        talk("Opening YouTube")
        webbrowser.open("https://youtube.com")

    # 🔍 SEARCH
    elif "search" in command:
        search = command.replace("search", "")
        talk(f"Searching {search}")
        webbrowser.open(f"https://www.google.com/search?q={search}")

    # 💻 OPEN CHROME
    elif "open chrome" in command:
        talk("Opening Chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    # 📝 NOTEPAD
    elif "notepad" in command:
        talk("Opening Notepad")
        os.system("notepad")

    # ❤️ PERSONAL
    elif "kaise ho" in command:
        talk("Main bilkul theek hoon Ritik ji, aap kaise ho")

    elif "meri story" in command:
        talk("Ritik ji, aapki story bahut emotional hai")

    # 🤖 REAL AI
    else:
        answer = ai_answer(command)
        talk(answer)
        save_memory(command, answer)

# 🔁 LOOP
while True:
    run_jarvis()
    idle_check()
    time.sleep(0.5)