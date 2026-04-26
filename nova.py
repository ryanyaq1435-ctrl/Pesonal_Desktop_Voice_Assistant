import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import pyjokes
import requests

engine=pyttsx3.init('sapi5')  #to use inbuild voices
voices=engine.getProperty('voices')
#print(voices[1].id)
engine.setProperty('voice',voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hours = int(datetime.datetime.now().hour)
    if hours>=0 and hours<12:
        speak("Good Morning!")
    elif hours>=12 and hours < 15:
        speak("Good Afternoon!")
    elif hours>=15 and hours<=22:
        speak("Good Evening!")
    else:
        speak("Good Night!")
    speak("I am Nova . How can i help you")

def takeCommand():
    #it takes microphone input from the user and returns string output
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1   #sec of non-speaking audio before a phrase is consdered complete
        audio = r.listen(source)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
        except Exception as e:
            #print(e)

            print("Say that again please...")
            return "None"
        return query
def takenote():
    speak("What should i write, sir?")
    note=takeCommand()
    with open("notes.txt" , "w") as file:
        file.write(note + "\n")
    speak("Note taken successfully!")
    
def readnote():
    with open("notes.txt" , "r") as file:
        notes=file.read()
    if notes:
        speak("Here are your notes")
        print(notes)
        speak(notes)
    else:
        speak("You have no saved notes.")

def tellJoke():
    joke = pyjokes.get_joke()
    print(joke)
    speak(joke)


def getWeather(city):
    api_key = "0c351d2f84bdd040288443420197bb05" 
    api_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(api_url)
        json_data = response.json()
        #print(json_data)  # To see the full response
        
        if json_data['cod'] != 200:
            speak("City not found. Please try again.")
            print(f"Error: {json_data['message']}")  # Print the error message
        else:
            condition = json_data['weather'][0]['main']
            description = json_data['weather'][0]['description']
            temp = json_data['main']['temp']
            pressure = json_data['main']['pressure']
            humidity = json_data['main']['humidity']
            wind_speed = json_data['wind']['speed']
            
            report = f"The temperature in {city} is {temp} degrees Celsius with {description}. " \
                     f"Humidity is {humidity}% and wind speed is {wind_speed} meters per second."
            
            print(report)
            speak(report)
            
    except Exception as e:
        print(f"Error occurred: {e}")
        speak("Sorry, I couldn't retrieve the weather information. Please try again later.")



if __name__ == "__main__":
    wishMe()
    while True:
        
        query = takeCommand().lower()
        
        #Logic for executing tasks based on queries
        if 'wikipedia' in query:
            speak('Searching wikipedia..')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=3)
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
            
        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open stack overflow' in query:
            webbrowser.open("stackoverflow.com")
            
        elif 'open facebook' in query:
            webbrowser.open("facebook.com")

        elif 'play music' in query:
            music_dir = 'C:\\Users\\rohit\\Music'
            songs = os.listdir(music_dir)
            #print(songs)
            os.startfile(os.path.join(music_dir,songs[2]))
            
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f" Sir , the time is: {strTime}")
            
        elif 'open vs code' in query:
            path='"C:\\Users\\rohit\\Downloads\\Code.exe"'
            os.startfile(path)
        elif 'shutdown' in query:
            os.system("shutdown /s /t 1")

        elif 'restart' in query:
            os.system("shutdown /r /t 1")

        
        elif 'open calculator' in query:
            os.system('start calc')
            
        elif 'open notepad' in query:
            os.startfile("C:\\Windows\\system32\\notepad.exe")

        elif 'take note' in query:
            takenote()
            
        elif 'read note' in query:
            readnote()
            
        elif 'joke' in query:
            tellJoke()
            
        elif 'stop' in query:
            speak("Thanks for talking sir. Have a nice day")
            break
        
        elif 'weather in' in query:
            city = query.replace('what is the weather in', '').strip()
            getWeather(city)

        
       
