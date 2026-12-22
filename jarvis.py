import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os
from dotenv import load_dotenv

recognizer = sr.Recognizer()
engine = pyttsx3.init()
load_dotenv()
news_api = os.getenv("NEWS_API_KEY")

def old_speak(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
     tts = gTTS(text)
     tts.save('temp.mp3')
     pygame.mixer.init()
     pygame.mixer.music.load('temp.mp3')
     pygame.mixer.music.play()
     while pygame.mixer.music.get_busy():
          pygame.time.Clock().tick(10)
     pygame.mixer.music.unload()
     os.remove("temp.mp3")

def aiProcess(command):
          client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))     
          completion = client.chat.completions.create(
          model="gpt-4o-mini",
          messages=[
              {"role": "user", "content": f"You are a virtual assistant named Jarvis. You are helpful, creative, clever, and very friendly. You will respond to the user's commands and questions in a concise and informative manner.Give short responses. The user has asked you to: {command}."}
          ]
          ) 
          return completion.choices[0].message.content

def processCommand(command):
    # Placeholder for command processing logic
    print(f"Processing command: {command}")
    if "open google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "what time is it" in command.lower():
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        speak(f"The current time is {current_time}")
    elif "news" in command.lower():
        speak("Opening Google News")
        r = requests.get("https://newsdata.io/api/2/news? apikey=pub_44b74dcf34e0404e87485a4e712e7118&q=football%20OR%20soccer&country=it,es,mx,ar,ng&language=en&category=sports&remove_duplicate=1")
        if r.status_code == 200:
             data = r.json()

             articles = data.get('articles',[])

             for article in articles:
                  speak(article['title'])

    else:
         output = aiProcess(command)
         speak(output)

if __name__ == "__main__":
    speak("Initializing Jarvis.....")
    while True:
        # Listen for wake word "Jarvis"
        #obtain audio from the microphone
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                        print("Listening for wake word 'Jarvis'...")
                        audio = r.listen(source)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                 speak("Yes sir, I am listening.")
                 #Listen for command
                 with sr.Microphone() as source:
                    print("Jarvis Active..")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)
                    
                    
                 
        except Exception as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))