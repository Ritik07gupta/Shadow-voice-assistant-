import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os
import datetime
import sys
import pyjokes
import json
import tkinter as tk
# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init() 
newsapi = "61d04857b75944b08e672385a1a0eada"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 

def aiProcess(command):
    client = OpenAI(api_key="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",
    )

    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
        {"role": "user", "content": command}
    ]
    )

    return completion.choices[0].message.content

def wish():
    hour=int(datetime.datetime.now().hour)

    if hour>=0 and hour<=12:
        speak("good morning sir")
    elif hour>12 and hour <18:
        speak("good afternoon sir")
    else:
        speak("good evening")
    speak("i am shadow sir .please tell me how can i help you")


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)

    elif "tell me latest news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/everything?q=tesla&from=2024-10-09&sortBy=publishedAt&apiKey=61d04857b75944b08e672385a1a0eada")
        
        speak("please wait!")
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # Print the headlines
            for article in articles:
                speak(article['title'])
 


    elif "you can sleep" in c.lower():
        speak("Goodbye!")
        sys.exit()
    elif "tell me a joke" in c.lower():
        joke = pyjokes.get_joke()
        print("Here's a joke for you:")
        print(joke) 
        speak(joke)    
   
  
   


    else:
        # Let OpenAI handle the request
        output = aiProcess(c)
        speak(output) 





if __name__ == "__main__":
    speak("Initializing shadow....")
    wish()
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
         
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            print(f"You said: {word}")
            if(word.lower() == "shadow"):
                speak("Yes sir")
                # Listen for command
                with sr.Microphone() as source:
                    print("shadow Actived...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print(f"You said: {command}")
                    processCommand(command)


        except Exception as e:
            print("Error; {0}".format(e))
           


